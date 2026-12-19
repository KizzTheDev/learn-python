### Week 1 - see EXERCISES.md

while True:
    try:
        weight = float(input("Enter weight lifted (kg): "))
        if weight <= 0:
            print("Please enter a postive number")
            continue

        reps = int(input("Enter total amount of reps: "))
        one_rp = round(weight * (1 + reps / 30), 2)
        print(f"*Training summary*\nYour rep max is {one_rp}\nYour training weight:")
        for x in [0.6, 0.7, 0.8, 0.9]:
                        training_kg = round(x * one_rp / 2.5) * 2.5
                        print(f"{x * 100:.0f}%: {training_kg}kg")
        break
    except ValueError:
            print("Please print a whole number")

