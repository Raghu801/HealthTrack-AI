
"""Adaptive, symptom-specific follow-up questions for HealthTrack AI."""

QUESTION_BANK = {
    "fever": [
        ("temperature", "What is your measured temperature?", ["Below 38°C", "38–39°C", "39–40°C", "Above 40°C", "Not measured"]),
        ("fever_duration", "How long have you had the fever?", ["Started today", "1–2 days", "3–5 days", "More than 5 days"]),
        ("fever_pattern", "How does the fever behave?", ["Constant", "Comes and goes", "Mostly at night", "Getting worse"]),
        ("chills", "Are you experiencing chills or shivering?", ["Yes", "No"]),
        ("sweating", "Are you sweating more than usual?", ["Yes", "No"]),
        ("fever_medicine", "Have you taken anything for the fever?", ["No", "Paracetamol", "Other medicine", "Not sure"]),
    ],
    "cold": [
        ("cold_duration", "How long have you had these cold symptoms?", ["Started today", "1–2 days", "3–5 days", "More than 5 days"]),
        ("nose_symptom", "What is happening with your nose?", ["Runny nose", "Blocked nose", "Both", "Neither"]),
        ("nasal_discharge", "If you have a runny nose, what does the discharge look like?", ["Clear and watery", "White", "Yellow", "Green", "No discharge"]),
        ("sneezing", "Are you sneezing frequently?", ["Yes", "No"]),
        ("throat_symptom", "How does your throat feel?", ["Normal", "Sore", "Scratchy or itchy", "Painful when swallowing"]),
        ("cough_type", "Are you coughing?", ["No cough", "Dry cough", "Cough with mucus"]),
        ("cold_exposure", "Have you recently been around someone with a cold or flu?", ["Yes", "No", "Not sure"]),
    ],
    "headache": [
        ("headache_duration", "How long have you had the headache?", ["Less than an hour", "Several hours", "1–2 days", "More than 2 days"]),
        ("headache_location", "Where do you feel the headache?", ["Forehead", "One side", "Both sides", "Back of head", "Around eyes", "Entire head"]),
        ("headache_severity", "How severe is the headache?", ["Mild", "Moderate", "Severe", "Worst headache I have experienced"]),
        ("headache_onset", "How did the headache begin?", ["Gradually", "Suddenly", "After an injury"]),
        ("light_sensitivity", "Does bright light bother you?", ["Yes", "No"]),
        ("headache_nausea", "Do you also feel nauseated or vomit?", ["Yes", "No"]),
        ("headache_vision", "Have you noticed blurred vision or other vision changes?", ["Yes", "No"]),
    ],
    "vomiting": [
        ("vomit_duration", "How long have you been vomiting?", ["Started today", "1 day", "2–3 days", "More than 3 days"]),
        ("vomit_frequency", "How many times have you vomited in the last 24 hours?", ["Once", "2–3 times", "4–6 times", "More than 6 times"]),
        ("vomit_appearance", "What does the vomit look like?", ["Food contents", "Clear fluid", "Yellow or green", "Blood or coffee-ground appearance", "Not sure"]),
        ("fluid_intake", "Can you keep water or other fluids down?", ["Yes", "Sometimes", "No"]),
        ("vomit_food_relation", "When does vomiting usually happen?", ["After eating", "After drinking", "In the morning", "At any time"]),
        ("vomit_pain", "Do you have stomach pain along with vomiting?", ["Yes", "No"]),
    ],
    "diarrhoea": [
        ("stool_duration", "How long have you had loose stools?", ["Started today", "1–2 days", "3–5 days", "More than 5 days"]),
        ("stool_frequency", "How many loose stools have you had today?", ["1–2", "3–5", "6 or more"]),
        ("stool_appearance", "Have you noticed anything unusual in your stool?", ["Watery", "Mucus", "Blood", "Black or tar-like", "No unusual appearance"]),
        ("stool_food", "Did this begin after eating anything unusual?", ["Yes", "No", "Not sure"]),
        ("dehydration", "Are you experiencing a very dry mouth, intense thirst, or reduced urination?", ["Yes", "No"]),
    ],
    "stomach": [
        ("pain_location", "Where exactly is the stomach pain?", ["Upper abdomen", "Lower abdomen", "Right side", "Left side", "Around the navel", "Entire abdomen"]),
        ("pain_duration", "How long have you had this pain?", ["Started today", "1–2 days", "3–5 days", "More than 5 days"]),
        ("pain_severity", "How severe is the pain?", ["Mild", "Moderate", "Severe"]),
        ("pain_pattern", "How does the pain behave?", ["Constant", "Comes and goes", "After eating", "During movement"]),
        ("food_relation", "Does eating change the pain?", ["Gets worse", "Gets better", "No change", "Not sure"]),
        ("stomach_bloating", "Do you also have bloating or gas?", ["Yes", "No"]),
    ],
    "food": [
        ("food_recent", "Have you eaten food from outside recently?", ["Yes", "No"]),
        ("food_timing", "When did you eat that food?", ["Within 6 hours", "6–12 hours ago", "12–24 hours ago", "More than a day ago", "Not applicable"]),
        ("food_type", "What kind of food did you eat?", ["Street food", "Restaurant food", "Home-cooked food", "Dairy products", "Seafood or meat", "Other", "Not applicable"]),
        ("others_ill", "Did anyone else who ate the same food become unwell?", ["Yes", "No", "Not sure"]),
        ("water_exposure", "Have you consumed water from an unfamiliar or untreated source?", ["Yes", "No", "Not sure"]),
    ],
    "skin": [
        ("rash_duration", "How long has the skin problem been present?", ["Started today", "1–2 days", "3–7 days", "More than a week"]),
        ("rash_location", "Where is the affected skin?", ["Face", "Arms", "Legs", "Torso", "Multiple areas", "Other"]),
        ("rash_appearance", "What does the affected area look like?", ["Red patches", "Small bumps", "Blisters", "Dry or flaky skin", "Swelling", "Open wound"]),
        ("rash_sensation", "What do you feel on the affected skin?", ["Itching", "Pain", "Burning", "No discomfort"]),
        ("rash_spread", "Is the affected area spreading?", ["Yes", "No", "Not sure"]),
        ("new_product", "Have you recently used a new soap, cream, detergent, or cosmetic?", ["Yes", "No"]),
    ],
    "bite": [
        ("bite_type", "What do you think caused the bite or sting?", ["Mosquito", "Ant", "Bee or wasp", "Tick", "Spider", "Animal", "Unknown"]),
        ("bite_time", "When did the bite or sting happen?", ["Within an hour", "Today", "1–2 days ago", "More than 2 days ago"]),
        ("bite_location", "Where were you bitten?", ["Arm or hand", "Leg or foot", "Face or neck", "Multiple areas", "Other"]),
        ("bite_reaction", "What happened around the bite?", ["Small bump", "Redness", "Swelling", "Itching", "Severe pain"]),
        ("bite_spread", "Is the redness or swelling spreading?", ["Yes", "No", "Not sure"]),
        ("bite_allergy", "Are you having trouble breathing or swelling of your lips, tongue, or throat?", ["Yes", "No"]),
    ],
    "scratch": [
        ("wound_cause", "What caused the scratch or cut?", ["My own scratch", "Object or surface", "Animal scratch", "Human scratch", "Not sure"]),
        ("wound_time", "When did it happen?", ["Within an hour", "Today", "1–2 days ago", "More than 2 days ago"]),
        ("wound_depth", "How deep does the wound appear?", ["Surface scratch", "Small cut", "Deep cut", "Not sure"]),
        ("wound_bleeding", "Is it still bleeding?", ["No", "A little", "Yes, heavily"]),
        ("wound_cleaning", "Have you cleaned the wound?", ["Yes, with clean water", "Yes, with antiseptic", "No"]),
        ("wound_infection", "Have you noticed increasing redness, warmth, swelling, or pus?", ["Yes", "No", "Not sure"]),
    ],
    "urinary": [
        ("urination_pain", "Do you feel pain or burning while urinating?", ["Yes", "No"]),
        ("urine_frequency", "Are you urinating more frequently than usual?", ["Yes", "No"]),
        ("urine_colour", "What colour is your urine?", ["Pale yellow", "Dark yellow", "Brown or tea-coloured", "Red or pink", "Not sure"]),
        ("urine_fever", "Do you also have fever or chills?", ["Yes", "No"]),
    ],
    "respiratory": [
        ("cough_duration", "How long have you been coughing?", ["Started today", "1–2 days", "3–7 days", "More than a week"]),
        ("cough_type", "What type of cough do you have?", ["Dry cough", "Cough with mucus", "Both", "No cough"]),
        ("mucus_colour", "If you produce mucus, what colour is it?", ["Clear", "White", "Yellow", "Green", "Blood-stained", "No mucus"]),
        ("breathing", "Are you experiencing difficulty breathing?", ["Yes", "No"]),
        ("chest_pain", "Do you have chest pain?", ["Yes", "No"]),
    ],
    "dizziness": [
        ("dizziness_duration", "How long have you felt dizzy?", ["A few seconds", "Minutes", "Hours", "Several days"]),
        ("dizziness_type", "How would you describe it?", ["Room spinning", "Feeling faint", "Unsteady balance", "Light-headed"]),
        ("dizziness_trigger", "When does it happen?", ["When standing up", "When moving my head", "Even while resting", "Other"]),
        ("dizziness_fainting", "Have you fainted or nearly fainted?", ["Yes", "No"]),
    ],
}


KEYWORDS = {
    "fever": ["fever", "high temperature", "chills"],
    "cold": ["cold", "runny nose", "blocked nose", "nasal congestion", "sneezing", "sore throat"],
    "headache": ["headache", "migraine"],
    "vomiting": ["vomit", "vomiting", "nausea"],
    "diarrhoea": ["diarrhoea", "diarrhea", "loose stool", "loose stools"],
    "stomach": ["stomach pain", "stomach ache", "abdominal pain", "belly pain"],
    "food": ["outside food", "street food", "food poisoning", "unhygienic food"],
    "skin": ["rash", "itch", "itching", "skin irritation", "blister"],
    "bite": ["bite", "bitten", "sting", "mosquito", "insect"],
    "scratch": ["scratch", "scratched", "cut", "wound"],
    "urinary": ["urine", "urination", "urinating", "burning urination"],
    "respiratory": ["cough", "breathing", "breathlessness", "mucus", "phlegm", "chest pain"],
    "dizziness": ["dizziness", "dizzy", "lightheaded", "light-headed", "vertigo"],
}


def _contains_any(text, phrases):
    padded = f" {text} "
    return any(f" {phrase} " in padded for phrase in phrases)


def get_question_flow(symptom_text, recognized_symptoms=None, answers=None):
    """Return only relevant, unanswered follow-up questions."""
    raw = str(symptom_text or "").lower().replace("_", " ")
    answers = answers or {}
    selected_groups = []

    for group, keywords in KEYWORDS.items():
        if _contains_any(raw, keywords):
            selected_groups.append(group)

    # Also use recognized model vocabulary to identify symptom groups.
    recognized_text = " ".join(str(s).lower().replace("_", " ") for s in (recognized_symptoms or []))

    for group, keywords in KEYWORDS.items():
        if _contains_any(recognized_text, keywords) and group not in selected_groups:
            selected_groups.append(group)

    questions = []
    seen = set()

    for group in selected_groups:
        for question_id, question, options in QUESTION_BANK[group]:
            if question_id not in seen:
                seen.add(question_id)
                if question_id not in answers:
                    questions.append({
                        "id": question_id,
                        "question": question,
                        "options": options,
                    })

    # Food exposure questions are useful when digestive symptoms are reported.
    if any(g in selected_groups for g in ["vomiting", "diarrhoea", "stomach"]) and "food" not in selected_groups:
        for item in QUESTION_BANK["food"]:
            qid, question, options = item
            if qid not in seen and qid not in answers:
                questions.append({"id": qid, "question": question, "options": options})

    if not questions and symptom_text:
        fallback = [
            ("general_duration", "How long have you been experiencing these symptoms?", ["Started today", "1–2 days", "3–7 days", "More than a week"]),
            ("general_progression", "How are your symptoms changing?", ["Improving", "Staying the same", "Getting worse"]),
            ("daily_impact", "How much are these symptoms affecting your daily activities?", ["A little", "Moderately", "Severely"]),
        ]

        for qid, question, options in fallback:
            if qid not in answers:
                questions.append({
                    "id": qid,
                    "question": question,
                    "options": options
                })

    return questions


def get_safety_alerts(answers):
    """Return safety messages for selected concerning answers."""
    alerts = []

    urgent = {
        "vomit_appearance": {
            "Blood or coffee-ground appearance":
                "Vomiting blood or material resembling coffee grounds needs urgent medical assessment."
        },
        "fluid_intake": {
            "No": "Being unable to keep fluids down can cause dehydration. Seek prompt medical assessment."
        },
        "temperature": {
            "Above 40°C": "A temperature above 40°C needs urgent medical assessment."
        },
        "bite_allergy": {
            "Yes": "Breathing difficulty or swelling of the lips, tongue, or throat after a bite may be a severe allergic reaction. Seek emergency help now."
        },
        "breathing": {
            "Yes": "Difficulty breathing needs urgent medical assessment. If severe, seek emergency help now."
        },
        "chest_pain": {
            "Yes": "Chest pain needs urgent medical assessment, especially with breathlessness, sweating, or faintness."
        },
        "headache_severity": {
            "Worst headache I have experienced": "A sudden or extremely severe headache needs urgent medical assessment."
        },
        "headache_onset": {
            "Suddenly": "A sudden severe headache needs urgent medical assessment."
        },
        "headache_vision": {
            "Yes": "New vision changes with a headache need prompt medical assessment."
        },
        "dizziness_fainting": {
            "Yes": "Fainting or nearly fainting needs medical assessment."
        },
        "wound_bleeding": {
            "Yes, heavily": "Heavy or persistent bleeding needs urgent medical attention."
        },
        "wound_cause": {
            "Animal scratch": "An animal scratch that breaks the skin should be assessed promptly for wound care and vaccination needs."
        },
        "stool_appearance": {
            "Blood": "Blood in the stool needs prompt medical assessment.",
            "Black or tar-like": "Black, tar-like stool needs urgent medical assessment."
        },
    }

    for question_id, values in urgent.items():
        answer = answers.get(question_id)
        if answer in values:
            alerts.append(values[answer])

    return alerts
