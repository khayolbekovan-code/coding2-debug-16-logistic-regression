"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "ebe118278b08f73db8da879c1022d4d2"
GRADE_HASH = "4be9bef4a64e35717c9b30abb3909e0a2e292f66a678f1621c0ea17f713db1c0"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
