
"""Symptom normalization and experimental ML suggestions for HealthTrack AI."""

import re
from pathlib import Path

import joblib

MODEL_PATH = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "model.joblib"
)

EMPTY_MSG = "Please enter at least one symptom."
UNKNOWN_MSG = (
    "No recognized symptoms found. Please enter common symptom names "
    "such as fever, headache, cough, or runny nose."
)
FAIL_MSG = "Unable to generate experimental suggestions at this time."

# Everyday expressions mapped to tokens used by the training dataset.
SYNONYMS = {
    "cold": ["runny_nose", "nasal_congestion", "sneezing", "sore_throat"],
    "common_cold": ["runny_nose", "nasal_congestion", "sneezing", "sore_throat"],
    "blocked_nose": ["nasal_congestion"],
    "stuffy_nose": ["nasal_congestion"],
    "runny_nose": ["runny_nose"],
    "coughing": ["cough"],
    "dry_cough": ["dry_cough", "cough"],
    "wet_cough": ["wet_cough", "cough"],
    "high_temperature": ["fever"],
    "body_ache": ["body_pain", "muscle_pain"],
    "body_aches": ["body_pain", "muscle_pain"],
    "body_pain": ["body_pain", "muscle_pain"],
    "muscle_ache": ["muscle_pain"],
    "muscle_aches": ["muscle_pain"],
    "sore_throat": ["sore_throat"],
    "stomach_ache": ["stomach_pain"],
}


def load_model():
    """Load the trained scikit-learn pipeline."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model not found. Run: python models/train_model.py"
        )
    return joblib.load(MODEL_PATH)


def normalize_text(text):
    """Normalize free-text symptom input."""
    text = str(text or "").lower().strip()
    text = text.replace("-", " ")
    text = re.sub(r"[^a-z0-9,\s;]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_symptoms(text, known_vocabulary):
    """
    Match complete symptom phrases and individual symptom tokens.
    Multiword symptoms such as 'shortness of breath' are supported.
    """
    normalized = normalize_text(text)
    parts = re.split(r"[,;\n]+", normalized)
    found = []

    for part in parts:
        words = part.split()
        if not words:
            continue

        complete_phrase = "_".join(words)
        candidates = [complete_phrase]
        candidates.extend(SYNONYMS.get(complete_phrase, []))

        for candidate in candidates:
            if candidate in known_vocabulary:
                found.append(candidate)

        # Search phrases within a longer comma-separated symptom entry.
        for start in range(len(words)):
            for size in (4, 3, 2, 1):
                phrase_words = words[start:start + size]
                if not phrase_words:
                    continue

                candidate = "_".join(phrase_words)
                if candidate in known_vocabulary:
                    found.append(candidate)

                for synonym in SYNONYMS.get(candidate, []):
                    if synonym in known_vocabulary:
                        found.append(synonym)

    return list(dict.fromkeys(found))


def _get_pipeline_parts(model):
    """Validate the expected pipeline structure."""
    if not hasattr(model, "named_steps"):
        raise ValueError(
            "The saved model is not the expected scikit-learn pipeline."
        )

    vectorizer = model.named_steps.get("countvectorizer")
    if vectorizer is None:
        raise ValueError(
            "The model pipeline does not contain 'countvectorizer'."
        )

    return vectorizer


def get_recognized_symptoms(text):
    """Return symptom tokens recognized by the trained model vocabulary."""
    model = load_model()
    vectorizer = _get_pipeline_parts(model)
    vocabulary = vectorizer.vocabulary_
    return parse_symptoms(text, vocabulary)


def predict(text, top_n=5):
    """
    Return the top experimental model suggestions as (label, raw_score).

    Scores are outputs from the classifier. They are not medically
    validated probabilities and must not be interpreted as disease risk.
    """
    if not str(text or "").strip():
        raise ValueError(EMPTY_MSG)

    try:
        model = load_model()
        vectorizer = _get_pipeline_parts(model)
        vocabulary = vectorizer.vocabulary_

        symptoms = parse_symptoms(text, vocabulary)
        if not symptoms:
            raise ValueError(UNKNOWN_MSG)

        model_input = " ".join(symptoms)
        scores = model.predict_proba([model_input])[0]

        ranked = sorted(
            zip(model.classes_, scores),
            key=lambda item: float(item[1]),
            reverse=True,
        )

        ranked = [
            (str(condition), float(score))
            for condition, score in ranked
            if float(score) > 0
        ]

        return ranked[:max(1, int(top_n))]

    except ValueError:
        raise
    except Exception as error:
        raise RuntimeError(FAIL_MSG) from error


def get_prediction_explanations(text, predictions, top_features=5):
    """
    Explain each class ranking using the trained MultinomialNB model's
    learned log-likelihoods for the symptoms actually present.

    These are model-internal associations, not clinical explanations,
    causal findings, or proof that a symptom caused a condition.
    """
    if not predictions:
        return []

    model = load_model()
    vectorizer = _get_pipeline_parts(model)
    classifier = None

    for step_name in ("multinomialnb", "classifier", "model"):
        candidate = model.named_steps.get(step_name)
        if candidate is not None and hasattr(candidate, "feature_log_prob_"):
            classifier = candidate
            break

    if classifier is None:
        for candidate in model.named_steps.values():
            if hasattr(candidate, "feature_log_prob_"):
                classifier = candidate
                break

    if classifier is None:
        return [
            {
                "condition": str(condition),
                "matched_features": [],
                "explanation": (
                    "The saved classifier does not expose feature-level "
                    "associations, so its ranking cannot be explained."
                ),
            }
            for condition, _ in predictions
        ]

    recognized = parse_symptoms(text, vectorizer.vocabulary_)
    if not recognized:
        return []

    feature_names = vectorizer.get_feature_names_out()
    class_names = [str(x) for x in classifier.classes_]
    feature_indices = []

    for symptom in recognized:
        idx = vectorizer.vocabulary_.get(symptom)
        if idx is not None:
            feature_indices.append((symptom, idx))

    explanations = []

    for condition, _score in predictions[:5]:
        try:
            class_index = class_names.index(str(condition))
        except ValueError:
            explanations.append({
                "condition": str(condition),
                "matched_features": [],
                "explanation": "No class-level feature evidence was available."
            })
            continue

        contributions = []

        for symptom, idx in feature_indices:
            value = float(classifier.feature_log_prob_[class_index][idx])
            contributions.append((symptom, value))

        contributions.sort(key=lambda item: item[1], reverse=True)
        strongest = contributions[:max(1, int(top_features))]

        explanations.append({
            "condition": str(condition),
            "matched_features": [
                {
                    "symptom": symptom.replace("_", " "),
                    "learned_log_likelihood": round(value, 6)
                }
                for symptom, value in strongest
            ],
            "explanation": (
                "These are the entered symptom features with the strongest "
                "learned class associations among the features supplied. "
                "They describe how the model ranked the label, not a medical "
                "reason this person developed the condition."
            )
        })

    return explanations
