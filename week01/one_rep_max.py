### Week 1 - see EXERCISES.md

def ask_positive():
    while True:
        try:
            weight = float(input("Enter weight lifted (kg): "))
            reps = int(input("Enter total amount of reps: "))
            if weight <=0 or reps <= 0:
                print("Please enter a positive number")
            else:
                return reps,weight
        except ValueError:
             print("Please enter a number")

def calculation(reps, weight):
    one_rp = round(weight * (1 + reps / 30), 2)

    print(f"*Training summary*\nYour rep max is {one_rp}\nYour training weight:")

    for x in [0.6, 0.7, 0.8, 0.9]:
        training_kg = round(x * one_rp / 2.5) * 2.5
        print(f"{x * 100:.0f}%: {training_kg}kg")          

reps, weight = ask_positive()
    

calculation(reps,weight)

