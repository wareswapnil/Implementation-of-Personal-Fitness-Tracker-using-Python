from modules.data_entry import add_entry
from modules.preprocessing import load_and_clean
from modules.analysis import analyze_fitness
from modules.visualization import show_visuals
from modules.insights import generate_insights

FILE = "data/fitness.csv"

while True:
    print("\nSMART FITNESS ANALYTICS SYSTEM")
    print("1. Add Fitness Entry")
    print("2. Analyze Fitness Data")
    print("3. Exit")

    choice = input("Select option: ")

    if choice == "1":
        add_entry()

    elif choice == "2":
        df = load_and_clean(FILE)
        stats = analyze_fitness(df)

        print("\n--- ANALYSIS SUMMARY ---")
        for k, v in stats.items():
            print(f"{k.replace('_',' ').title()}: {v}")

        print("\n--- INSIGHTS ---")
        for i in generate_insights(stats):
            print("•", i)

        show_visuals(df)

    else:
        print("Exiting system.")
        break
