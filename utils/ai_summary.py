
"""Generate five patient-specific explanatory paragraphs using local Ollama.

The model's raw scores and feature evidence are supplied by the existing
HealthTrack AI predictor. They are not medical probabilities or diagnoses.
"""

import re
import ollama

MODEL_NAME = "llama3.2:3b"

FINAL_DISCLAIMER = (
    "**Disclaimer:** This is an AI-based experimental health assessment tool "
    "and not a medical diagnosis. For accurate evaluation, diagnosis, and "
    "treatment, please consult a qualified healthcare professional."
)


def _format_predictions(predictions):
    """Normalize and retain at most five predictions in their original order."""
    formatted = []

    for item in predictions or []:
        if isinstance(item, (tuple, list)) and len(item) >= 2:
            condition, score = item[0], item[1]
        elif isinstance(item, dict):
            condition = item.get("condition", item.get("label", "Unknown"))
            score = item.get("score")
        else:
            condition, score = str(item), None

        try:
            score = float(score) if score is not None else None
        except (TypeError, ValueError):
            score = None

        formatted.append((str(condition).replace("_", " "), score))

    return formatted[:5]


def _format_explanations(explanations):
    """Convert actual model feature evidence into compact prompt context."""
    if not explanations:
        return "No feature-level model evidence was available."

    blocks = []

    for item in explanations[:5]:
        name = str(item.get("condition", "Unknown")).replace("_", " ")
        features = item.get("matched_features") or []

        if features:
            feature_text = ", ".join(
                f"{feature.get('symptom', 'unknown')} "
                f"(learned log-likelihood "
                f"{feature.get('learned_log_likelihood', 'not available')})"
                for feature in features
            )
        else:
            feature_text = "No individual symptom-feature evidence was available."

        blocks.append(f"{name}: {feature_text}")

    return "\n".join(blocks)


def _clean_paragraphs(text, expected_count):
    """Remove accidental headings/bullets and return paragraph blocks."""
    text = (text or "").strip()
    text = re.sub(r"```(?:markdown)?", "", text, flags=re.IGNORECASE)
    text = text.replace("```", "").strip()

    # Split on blank lines. Any unwanted headings are stripped below.
    blocks = [
        part.strip()
        for part in re.split(r"\n\s*\n", text)
        if part.strip()
    ]

    cleaned = []

    for block in blocks:
        lines = []

        for line in block.splitlines():
            line = re.sub(r"^\s{0,3}#{1,6}\s*", "", line)
            line = re.sub(r"^\s*[-*]\s+", "", line)
            line = re.sub(r"^\s*\d+[.)]\s+", "", line)

            if line.strip():
                lines.append(line.strip())

        block = " ".join(lines).strip()

        if block:
            cleaned.append(block)

    # Keep only the requested number of condition paragraphs.
    return cleaned[:expected_count]


def generate_health_summary(symptoms, answers, predictions, explanations=None):
    """Return one natural-language paragraph per prediction, then one disclaimer."""

    symptom_text = (
        symptoms.strip()
        if isinstance(symptoms, str)
        else ", ".join(map(str, symptoms or []))
    )

    if isinstance(answers, dict) and answers:
        answers_text = "\n".join(
            f"- {question}: {answer}"
            for question, answer in answers.items()
        )
    else:
        answers_text = "No follow-up answers were provided."

    items = _format_predictions(predictions)

    if not items:
        return (
            "The symptom information entered was not sufficient for the app to "
            "generate a meaningful top-five model ranking. Please provide more "
            "specific symptom information if appropriate. Fever or any single "
            "symptom can have many possible causes, so no condition should be "
            "inferred from limited information.\n\n"
            + FINAL_DISCLAIMER
        )

    prediction_text = "\n".join(
        f"{index}. {name} — exact raw model score: "
        f"{score:.8f}" if score is not None
        else f"{index}. {name} — score unavailable"
        for index, (name, score) in enumerate(items, start=1)
    )

    feature_text = _format_explanations(explanations)

    prompt = f"""
Write the HealthTrack AI patient-facing explanation using simple, natural
English. The user wants exactly one separate paragraph for each predicted
condition. Do not use bullet points, numbered lists, subheadings, labels such
as "Definition" or "Why the model predicted it", or separate sections.

USER-REPORTED SYMPTOMS:
{symptom_text}

USER'S FOLLOW-UP ANSWERS:
{answers_text}

TOP-FIVE PREDICTIONS IN REQUIRED ORDER:
{prediction_text}

ACTUAL MODEL-INTERNAL FEATURE EVIDENCE:
{feature_text}

OUTPUT FORMAT — STRICT:
Write exactly {len(items)} paragraphs, one for each prediction, in the exact
order listed above. Begin each paragraph with the condition name in bold,
followed by a dash. Do not create an overall introduction or conclusion.

Inside EACH paragraph, naturally combine all of the following:
1. State the exact raw model score for that condition, if supplied. Preserve
   the numeric value to 8 decimal places. Do not convert it to a percentage.
2. Explain what the condition is and what part of the body it generally affects.
3. Explain common medical causes or mechanisms of that condition in general
   terms. Do NOT claim that any of those causes happened to this user.
4. Explain why the ML model ranked it, referring only to the user's actual
   symptoms and the supplied model-internal feature evidence. If no evidence
   is supplied for a feature, do not invent one.
5. Explain how the user's reported symptoms may or may not fit the condition,
   and mention when the symptoms are nonspecific or important information is
   missing.
6. Make clear, in natural wording, that a learned statistical association is
   not proof of the condition and cannot establish why this individual became ill.

SINGLE-SYMPTOM HANDLING:
- If the user supplied only one recognized symptom (for example, fever),
  still write all {len(items)} condition paragraphs using the model's actual
  top-five outputs. Do not say that no ranking was generated.
- Explicitly explain naturally in each paragraph that one symptom is a weak
  and nonspecific basis for ranking, and that the listed condition is only
  where the experimental classifier placed that label.
- Do not imply that the top-ranked label is the likely diagnosis or actual
  cause. Explain that many different conditions can share the same symptom.

MEDICAL ACCURACY RULES:
- Never say the user has any predicted condition.
- Never state or imply that the model has identified the actual cause.
- Do not claim that a symptom caused a disease or that the model knows why
  this person became ill.
- Do not invent symptoms, follow-up answers, age, sex, history, exposures,
  travel, examination findings, or test results.
- Do not invent a specific model feature association. Use only the evidence
  block above. If feature evidence is absent, say the model's ranking cannot
  be explained reliably at symptom-feature level.
- Give a cautious, general definition. If you are unsure what a label means,
  say that the label cannot be reliably interpreted rather than guessing.
- Raw model scores are not calibrated probabilities, diagnostic confidence,
  or a person's chance of having a condition.
- The training dataset is synthetic and has not been clinically validated.
- Do not include advice sections, extra possible-condition sections, or any
  disclaimer. Python will append exactly one disclaimer after your paragraphs.

Return ONLY the {len(items)} paragraphs. Separate each paragraph with one
blank line. No title, no list, no headings, and no disclaimer.
"""

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You write cautious health education. Follow the exact "
                        "paragraph-only output format. Never invent patient "
                        "facts or claim a diagnosis or actual cause."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            options={"temperature": 0.1, "num_predict": 2200},
        )

        raw_content = response["message"]["content"].strip()
        paragraphs = _clean_paragraphs(raw_content, len(items))

        # If Ollama fails to return one paragraph per prediction,
        # fail clearly rather than displaying a malformed report.
        if len(paragraphs) != len(items):
            raise RuntimeError(
                f"Ollama returned {len(paragraphs)} paragraphs for "
                f"{len(items)} predictions. Please try generating the report again."
            )

        # Guarantee each paragraph starts with the correct condition name.
        final_paragraphs = []

        for (condition, _score), paragraph in zip(items, paragraphs):
            if condition.lower() not in paragraph.lower()[:160]:
                paragraph = f"**{condition}** — {paragraph}"

            final_paragraphs.append(paragraph)

        return "\n\n".join(final_paragraphs) + "\n\n" + FINAL_DISCLAIMER

    except Exception as error:
        raise RuntimeError(
            f"Unable to generate AI summary with Ollama: {error}"
        ) from error
