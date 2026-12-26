"""Core logic for the Medical Simple Agent (general information only)."""

RED_FLAGS = ("chest pain", "difficulty breathing", "unconscious", "severe bleeding",
             "suicidal", "stroke", "seizure")

DISCLAIMER = ("General information only — not medical advice, diagnosis or treatment. "
              "Consult a qualified healthcare professional; seek emergency care for urgent symptoms.")


def assess(message: str) -> dict:
    """Return a structured general-information response for a health question."""
    text = (message or "").strip().lower()
    urgent = any(flag in text for flag in RED_FLAGS)
    if urgent:
        body = ("Your message mentions a possible emergency symptom. "
                "Please seek urgent in-person medical care or call your local emergency number now.")
    elif not text:
        body = "Please describe your question or symptoms in a sentence or two."
    else:
        body = ("Thanks for your question. For general information: rest, hydration and "
                "monitoring symptoms help with many minor issues, but persistent, worsening "
                "or worrying symptoms should be assessed by a doctor in person.")
    return {"urgent": urgent, "response": body, "disclaimer": DISCLAIMER}
