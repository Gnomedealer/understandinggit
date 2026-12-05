"""Simple pig feed tracker.

Enter pounds of corn and grass for each feeding. The program shows the
percentage of corn and grass for that feeding and for all feedings so far.
Each feeding is saved with today's date to feedings.csv, so the history
is kept between runs. The monthly report adds up the feedings for each
month and shows that month's corn and grass percentages, and how far
the corn share is from the target (70% corn by default).
"""

import csv
import os
from datetime import date

CSV_FILE = "feedings.csv"
FIELDS = ["date", "corn_lbs", "grass_lbs", "corn_pct", "grass_pct"]

TARGET_CORN_PCT = 70.0  # goal: 70% corn, 30% grass
TOLERANCE_PCT = 5.0     # within this many points of the target counts as on target


def get_pounds(prompt):
    """Ask for a number of pounds until the user enters a valid, non-negative number."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print("  Please enter a number (for example 12 or 3.5).")
            continue
        if value < 0:
            print("  Pounds can't be negative.")
            continue
        return value


def percentages(corn, grass):
    """Return (corn %, grass %) for the given pounds."""
    total = corn + grass
    if total == 0:
        return 0.0, 0.0
    return corn / total * 100, grass / total * 100


def load_totals():
    """Read the CSV and return (total corn, total grass, number of feedings)."""
    total_corn = 0.0
    total_grass = 0.0
    count = 0
    if not os.path.exists(CSV_FILE):
        return total_corn, total_grass, count
    with open(CSV_FILE, newline="") as f:
        for row in csv.DictReader(f):
            total_corn += float(row["corn_lbs"])
            total_grass += float(row["grass_lbs"])
            count += 1
    return total_corn, total_grass, count


def save_feeding(corn, grass):
    """Append one feeding, with today's date, to the CSV file."""
    is_new = not os.path.exists(CSV_FILE)
    corn_pct, grass_pct = percentages(corn, grass)
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if is_new:
            writer.writeheader()
        writer.writerow({
            "date": date.today().isoformat(),
            "corn_lbs": f"{corn:.2f}",
            "grass_lbs": f"{grass:.2f}",
            "corn_pct": f"{corn_pct:.1f}",
            "grass_pct": f"{grass_pct:.1f}",
        })


def target_status(corn_pct):
    """Describe how a corn percentage compares with the target."""
    diff = corn_pct - TARGET_CORN_PCT
    if abs(diff) <= TOLERANCE_PCT:
        label = "on target"
    elif diff < 0:
        label = "too little corn"
    else:
        label = "too much corn"
    return f"{diff:+.1f} pts, {label}"


def monthly_report():
    """Print corn/grass totals and percentages for each month in the CSV."""
    if not os.path.exists(CSV_FILE):
        print("No feedings saved yet.\n")
        return

    months = {}  # "YYYY-MM" -> [corn lbs, grass lbs, number of feedings]
    with open(CSV_FILE, newline="") as f:
        for row in csv.DictReader(f):
            month = row["date"][:7]
            totals = months.setdefault(month, [0.0, 0.0, 0])
            totals[0] += float(row["corn_lbs"])
            totals[1] += float(row["grass_lbs"])
            totals[2] += 1

    if not months:
        print("No feedings saved yet.\n")
        return

    print("\nMonthly report")
    print(f"Target: {TARGET_CORN_PCT:.0f}% corn, {100 - TARGET_CORN_PCT:.0f}% grass "
          f"(on target = within {TOLERANCE_PCT:.0f} points)")
    print(f"  {'Month':<10}{'Feedings':>9}{'Corn lbs':>11}{'Grass lbs':>11}"
          f"{'Corn %':>9}{'Grass %':>9}   vs target")
    for month in sorted(months):
        corn, grass, count = months[month]
        corn_pct, grass_pct = percentages(corn, grass)
        print(f"  {month:<10}{count:>9}{corn:>11.1f}{grass:>11.1f}"
              f"{corn_pct:>8.1f}%{grass_pct:>8.1f}%   {target_status(corn_pct)}")
    print()


def record_feedings():
    """Ask for feedings, save each one, and show running percentages."""
    total_corn, total_grass, feeding = load_totals()
    if feeding:
        corn_pct, grass_pct = percentages(total_corn, total_grass)
        print(f"Found {feeding} earlier feeding(s): "
              f"{corn_pct:.1f}% corn, {grass_pct:.1f}% grass so far.\n")

    while True:
        feeding += 1
        print(f"Feeding #{feeding} ({date.today().isoformat()})")
        corn = get_pounds("  Pounds of corn:  ")
        grass = get_pounds("  Pounds of grass: ")

        save_feeding(corn, grass)
        total_corn += corn
        total_grass += grass

        corn_pct, grass_pct = percentages(corn, grass)
        print(f"  This feeding: {corn_pct:.1f}% corn, {grass_pct:.1f}% grass "
              f"({corn + grass:.1f} lbs)")

        all_corn_pct, all_grass_pct = percentages(total_corn, total_grass)
        print(f"  Overall:      {all_corn_pct:.1f}% corn, {all_grass_pct:.1f}% grass "
              f"({total_corn:.1f} lbs corn, {total_grass:.1f} lbs grass)\n")

        again = input("Add another feeding? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            break
        print()

    print("\nDiet summary (all saved feedings)")
    print(f"  Total corn:  {total_corn:.1f} lbs ({all_corn_pct:.1f}%)")
    print(f"  Total grass: {total_grass:.1f} lbs ({all_grass_pct:.1f}%)")
    print(f"  Vs {TARGET_CORN_PCT:.0f}% corn target: {target_status(all_corn_pct)}\n")


def main():
    print("Pig Feed Tracker")
    print(f"Feedings are saved to {CSV_FILE}.\n")

    while True:
        print("1) Record feedings")
        print("2) Monthly report")
        print("3) Quit")
        choice = input("Choose 1, 2 or 3: ").strip()
        print()
        if choice == "1":
            record_feedings()
        elif choice == "2":
            monthly_report()
        elif choice == "3":
            break
        else:
            print("Please choose 1, 2 or 3.\n")


if __name__ == "__main__":
    main()
