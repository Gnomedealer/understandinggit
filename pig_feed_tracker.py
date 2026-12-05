"""Pig feed calculator: enter pounds of corn and grass, get the diet percentages."""

corn = float(input("Pounds of corn:  "))
grass = float(input("Pounds of grass: "))

total = corn + grass
if total == 0:
    print("Enter more than 0 pounds in total.")
else:
    corn_pct = corn / total * 100
    print(f"Corn:  {corn_pct:.1f}%")
    print(f"Grass: {grass / total * 100:.1f}%")
    print(f"Target is 70% corn: {corn_pct - 70:+.1f} points")
