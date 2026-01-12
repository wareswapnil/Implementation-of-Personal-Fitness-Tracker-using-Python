import pandas as pd
from datetime import date

FILE = "data/fitness.csv"

def add_entry():
    today = date.today()
    weight = float(input("Enter weight (kg): "))
    calories = int(input("Enter calories intake: "))
    workout = int(input("Enter workout minutes: "))
    steps = int(input("Enter steps walked: "))

    df = pd.DataFrame(
        [[today, weight, calories, workout, steps]],
        columns=["date", "weight", "calories", "workout_minutes", "steps"]
    )

    df.to_csv(FILE, mode='a', header=False, index=False)
    print("✔ Fitness data saved successfully.")
