FAKE_AVAILABILITY = {
    "2026-05-25": "Available Monday morning at 09:00 AM and mid-afternoon at 02:30 PM.",
    "2026-05-26": "Free Tuesday late morning at 11:00 AM.",
    "2026-05-27": "Available Wednesday late afternoon at 04:00 PM.",
    "2026-05-28": "Open for a core morning meeting block on Thursday at 10:00 AM.",
    "2026-05-29": "Available early Friday afternoon at 01:00 PM."
}

def get_availability(date_str: str) -> str:
    """
    Simulates checking of Jeff's availability on a specific date
    :param date_str: A date in the format YYYY-MM-DD
    :return: dict: A small JSON like dictionary with available dates
    """

    if not date_str:
        return {"status": "error", "message": "No date provided"}

    availability = FAKE_AVAILABILITY.get(date_str)

    if availability:
        return {
            "status": "completed",
            "message": f"On {date_str}, Jeff is {availability}."
        }

    return {
        "status": "error",
        "message": f"On {date_str}, Jeff is not available."
    }