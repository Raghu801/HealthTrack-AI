
"""
Condition name mapping for HealthTrack AI.

Automatically converts ML condition labels
into readable names for the Streamlit interface.
"""


def get_condition_name(condition_code):
    """
    Convert the model's condition label into
    a readable condition name.
    """

    if not condition_code:
        return "Unknown Condition"

    return str(condition_code).replace("_", " ")
