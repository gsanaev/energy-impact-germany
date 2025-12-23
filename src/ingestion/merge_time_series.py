from pathlib import Path
import pandas as pd


PROCESSED_DIR = Path("data/processed")
OUTPUT_FILE = PROCESSED_DIR / "merged_time_series.csv"


def load_energy_features() -> pd.DataFrame:
    """
    Load processed energy price features.
    """
    path = PROCESSED_DIR / "energy_features.csv"
    if not path.exists():
        raise FileNotFoundError(f"Missing energy features file: {path}")

    df = pd.read_csv(path, parse_dates=["date"])
    df = df.set_index("date").sort_index()

    return df


def merge_time_series() -> pd.DataFrame:
    """
    Merge all available time series into a single DataFrame.
    """
    energy_df = load_energy_features()

    # Start merged dataset with energy features
    merged_df = energy_df.copy()

    # ---- Future extensions ----
    # interest_rates_df = load_interest_rates()
    # merged_df = merged_df.join(interest_rates_df, how="left")

    # industrial_production_df = load_industrial_production()
    # merged_df = merged_df.join(industrial_production_df, how="left")

    # Basic validation
    assert merged_df.index.is_monotonic_increasing
    assert merged_df.index.is_unique

    return merged_df


def save_merged_data(df: pd.DataFrame) -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE)


def main() -> None:
    merged_df = merge_time_series()
    save_merged_data(merged_df)


if __name__ == "__main__":
    main()
