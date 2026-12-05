"""Pig feed calculator: enter pounds of corn and grass, get the diet percentages."""

corn = float(input("Pounds of corn:  "))
grass = float(input("Pounds of grass: "))

total = corn + grass
if total == 0:
    print("Enter more than 0 pounds in total.")
else:
    print(f"Corn:  {corn / total * 100:.1f}%")
    print(f"Grass: {grass / total * 100:.1f}%")
