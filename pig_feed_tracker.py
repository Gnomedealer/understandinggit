"""Pig feed calculator: enter pounds of corn and grass, get the diet percentages."""

# Target ratio of corn to grass: 7 parts corn to 3 parts grass (70% / 30%).
TARGET_CORN = 7
TARGET_GRASS = 3
TARGET = TARGET_CORN / (TARGET_CORN + TARGET_GRASS) * 100  # target % corn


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
else:
    corn_pct = corn / total * 100
    print(f"Corn:  {corn_pct:.1f}%")
    print(f"Grass: {grass / total * 100:.1f}%")
    if grass > 0:
        print(f"Ratio: {corn / grass:.2f} lbs corn per 1 lb grass "
              f"(target {TARGET_CORN / TARGET_GRASS:.2f})")
    print(f"Target is {TARGET_CORN}:{TARGET_GRASS} corn to grass "
          f"({TARGET:.0f}% corn): {status(corn_pct)}")
