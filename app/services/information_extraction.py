import re


def extract_entities(text: str) -> dict:
    return {
        "student_name": _match(r"name[:\s]+([A-Za-z ]+)", text),
        "roll_number": _match(r"roll\s*no[:\s]+([A-Za-z0-9-]+)", text),
        "subject": _match(r"subject[:\s]+([A-Za-z ]+)", text),
        "marks": _match(r"marks[:\s]+([0-9]+)", text),
        "date": _match(r"date[:\s]+([0-9\-/]+)", text),
        "attendance": _match(r"attendance[:\s]+([A-Za-z0-9%]+)", text),
    }


def _match(pattern: str, text: str) -> str | None:
    result = re.search(pattern, text, flags=re.IGNORECASE)
    return result.group(1).strip() if result else None
