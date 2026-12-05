"""Simple pig feed tracker.

Enter pounds of corn and grass for each feeding. The program shows the
percentage of corn and grass for that feeding and for all feedings so far.
"""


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


def main():
    print("Pig Feed Tracker")
    print("Enter pounds of corn and grass for each feeding.\n")

    total_corn = 0.0
    total_grass = 0.0
    feeding = 0

    while True:
        feeding += 1
        print(f"Feeding #{feeding}")
        corn = get_pounds("  Pounds of corn:  ")
        grass = get_pounds("  Pounds of grass: ")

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

    print("\nFinal diet summary")
    print(f"  Total corn:  {total_corn:.1f} lbs ({all_corn_pct:.1f}%)")
    print(f"  Total grass: {total_grass:.1f} lbs ({all_grass_pct:.1f}%)")


if __name__ == "__main__":
    main()
