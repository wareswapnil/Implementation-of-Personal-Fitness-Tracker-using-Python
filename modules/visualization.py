import matplotlib.pyplot as plt

def show_visuals(df):
    plt.figure(figsize=(14,4))

    plt.subplot(1,3,1)
    plt.plot(df["date"], df["weight"], marker='o')
    plt.title("Weight Trend")
    plt.xlabel("Date")
    plt.ylabel("Weight (kg)")

    plt.subplot(1,3,2)
    plt.bar(df["date"], df["workout_minutes"])
    plt.title("Workout Duration")
    plt.xlabel("Date")
    plt.ylabel("Minutes")

    plt.subplot(1,3,3)
    plt.plot(df["date"], df["steps"], color="green", marker='o')
    plt.title("Daily Steps")
    plt.xlabel("Date")
    plt.ylabel("Steps")

    plt.tight_layout()
    plt.show()
