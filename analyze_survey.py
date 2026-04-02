import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

DATA_FILE = "survey_data.csv"
COLUMN_NAME = "Satisfaction"


def main() -> None:
    df = pd.read_csv(DATA_FILE)

    if COLUMN_NAME not in df.columns:
        raise ValueError(f"Missing required column: {COLUMN_NAME}")

    order = [
        "Very Satisfied",
        "Satisfied",
        "Neutral",
        "Dissatisfied",
        "Very Dissatisfied",
    ]

    counts = df[COLUMN_NAME].value_counts().reindex(order, fill_value=0)

    print("Satisfaction counts:")
    print(counts)

    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(10, 6))
    sns.barplot(x=counts.index, y=counts.values, hue=counts.index, dodge=False, legend=False)
    plt.title("Survey Results: Satisfaction Levels")
    plt.xlabel("Satisfaction Level")
    plt.ylabel("Number of Responses")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()

    output_file = "satisfaction_bar_chart.png"
    plt.savefig(output_file, dpi=150)
    plt.show()
    print(f"\nChart saved to: {output_file}")


if __name__ == "__main__":
    main()
