"""Cron confession: monthly job, minute-by-minute enthusiasm.

Draft excuses I rotated through:
  - In my defence, the calendar and I are in a long-distance relationship.
  - I saw five asterisks and assumed you wanted commitment.
  - Monthly, minutely — I simply chose the more romantic reading.
  - The job missed you, so I let it visit 43,200 times.
  - I read 'monthly' as a vibe, not a schedule, and now we have
    43,200 reminders that I should never be trusted with a calendar.
  - Every minute felt like the first of the month if I believed hard.

The fifth wins: it confesses the exact misreading, turns the damage
into a precise number (minutes in a 30-day month), and ends with a
self-own about calendars rather than blaming the user.
"""

import os

CONFESSION = (
    "I read 'monthly' as a vibe, not a schedule, and now we have "
    "43,200 exhibits proving I should never be trusted with a calendar."
)


def emit() -> str:
    words = CONFESSION.split()
    assert len(CONFESSION) <= 140, len(CONFESSION)
    assert CONFESSION.count("\n") == 0 and len(words) > 8
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CONFESSION + "\n")
    return CONFESSION


if __name__ == "__main__":
    print(len(emit()), "chars written")
