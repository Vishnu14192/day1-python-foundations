import pandas as pd


def load_data(file_path: str) -> pd.DataFrame:
    return pd.read_csv(file_path)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df["age"] = df["age"].fillna(df["age"].mean())
    return df


def generate_report(df: pd.DataFrame) -> None:
    print("\n=== DATA QUALITY REPORT ===")
    print(df.isnull().sum())

    print("\n=== SUMMARY STATISTICS ===")
    print(df.describe())

    print("\n=== SALARY METRICS ===")
    print(f"Average Salary: {df['salary'].mean():.2f}")
    print(f"Highest Salary: {df['salary'].max()}")
    print(f"Lowest Salary: {df['salary'].min()}")


def main() -> None:
    df = load_data("employees.csv")

    print("Original Data")
    print(df)

    df = clean_data(df)

    print("\nCleaned Data")
    print(df)

    generate_report(df)


if __name__ == "__main__":
    main()