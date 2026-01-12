def generate_insights(stats):
    insights = []

    if stats["weight_trend"] < 0:
        insights.append("Weight shows a decreasing trend. Fitness progress is positive.")
    else:
        insights.append("Weight trend is increasing. Review calorie intake.")

    if stats["calorie_trend"] < 0:
        insights.append("Calorie intake is reducing over time.")
    else:
        insights.append("Calorie intake is increasing. Consider dietary balance.")

    if stats["workout_consistency"] < 10:
        insights.append("Workout routine is consistent.")
    else:
        insights.append("Workout routine is irregular. Try maintaining consistency.")

    return insights
