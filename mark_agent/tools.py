FAKE_AVAILABILITY = {
    "2026-05-25": "Available Monday early afternoon at 01:30 PM and evening at 06:00 PM.",
    "2026-05-26": "Free Tuesday bright and early at 08:30 AM.",
    "2026-05-27": "Available Wednesday lunch hour slot at 12:45 PM.",
    "2026-05-28": "Open for a late afternoon sync on Thursday at 03:15 PM.",
    "2026-05-29": "Available Friday morning wrap-up block at 10:30 AM."
}

def get_availability(date_str: str) -> str:
    """
    Simulates checking of Mark's availability on a specific date
    :param date_str: A date in the format YYYY-MM-DD
    :return: dict: A small JSON like dictionary with available dates
    """

    if not date_str:
        return {"status": "error", "message": "No date provided"}

    availability = FAKE_AVAILABILITY.get(date_str)

    if availability:
        return {
            "status": "completed",
            "message": f"On {date_str}, Mark is {availability}."
        }

    return {
        "status": "error",
        "message": f"On {date_str}, Mark is not available."
    }

from crewai.tools import BaseTool

class AvailabilityTools(BaseTool):
    name: str = "Mark's Calendar Availability Checker"
    description: str = (
        "Queries Mark's schedule for a single specific date. "
        "Input MUST be a single string formatted strictly as YYYY-MM-DD. "
        "If the user asks for a range of days, call this tool separate times for each individual date."
    )

    def _run(self, date_str: str) -> str:
        return get_availability(date_str)["message"]