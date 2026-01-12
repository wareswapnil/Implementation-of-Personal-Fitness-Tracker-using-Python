import numpy as np

def analyze_fitness(df):
    stats = {}

    stats["average_weight"] = round(df["weight"].mean(), 2)
    stats["min_weight"] = df["weight"].min()
    stats["max_weight"] = df["weight"].max()

    stats["avg_calories"] = int(df["calories"].mean())
    stats["total_workout"] = df["workout_minutes"].sum()
    stats["avg_steps"] = int(df["steps"].mean())

    # Trends
    stats["weight_trend"] = df["weight"].diff().mean()
    stats["calorie_trend"] = df["calories"].diff().mean()

    # Consistency
    stats["workout_consistency"] = round(np.std(df["workout_minutes"]), 2)

    return stats
