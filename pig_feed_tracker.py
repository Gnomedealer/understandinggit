"""Pig feed calculator: enter pounds of corn and grass, get the diet percentages.

Each run is saved with the date to feedings.csv, and a monthly log is shown.
"""

import csv
import os
from datetime import date

TARGET = 70  # target % corn
LOG_FILE = "feedings.csv"


def status(corn_pct):
    """Say whether the corn % is within 5 points of the target."""
    diff = corn_pct - TARGET
    if abs(diff) <= 5:
        word = "On track"
    elif diff > 0:
        word = "Too much corn"
    else:
        word = "Too little corn"
    return f"{diff:+.1f} points, {word}"


corn = float(input("Pounds of corn:  "))
grass = float(input("Pounds of grass: "))

total = corn + grass
if total == 0:
    print("Enter more than 0 pounds in total.")
    raise SystemExit

corn_pct = corn / total * 100
print(f"Corn:  {corn_pct:.1f}%")
print(f"Grass: {grass / total * 100:.1f}%")
print(f"Target is {TARGET}% corn: {status(corn_pct)}")

# Save this feeding with today's date.
new_file = not os.path.exists(LOG_FILE)
with open(LOG_FILE, "a", newline="") as f:
    writer = csv.writer(f)
    if new_file:
        writer.writerow(["date", "corn_lbs", "grass_lbs"])
    writer.writerow([date.today().isoformat(), corn, grass])

# Add up the pounds for each month and show the monthly log.
months = {}
with open(LOG_FILE, newline="") as f:
    for row in csv.DictReader(f):
        month = row["date"][:7]  # "YYYY-MM"
        c, g = months.get(month, (0, 0))
        months[month] = (c + float(row["corn_lbs"]), g + float(row["grass_lbs"]))

print("\nMonthly log")
for month, (c, g) in sorted(months.items()):
    pct = c / (c + g) * 100 if c + g else 0
    print(f"  {month}: {c:.0f} lbs corn, {g:.0f} lbs grass, "
          f"{pct:.1f}% corn ({status(pct)})")
