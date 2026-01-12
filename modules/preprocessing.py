import pandas as pd

def load_and_clean(file_path):
    df = pd.read_csv(file_path)

    # Remove missing values
    df.dropna(inplace=True)

    # Convert data types
    df["weight"] = df["weight"].astype(float)
    df["calories"] = df["calories"].astype(int)
    df["workout_minutes"] = df["workout_minutes"].astype(int)
    df["steps"] = df["steps"].astype(int)

    # Convert date
    df["date"] = pd.to_datetime(df["date"])

    return df
