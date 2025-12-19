from __future__ import annotations

from pathlib import Path
import pandas as pd
import numpy as np


RAW_DATA_PATH = Path("data/raw/energy_prices_eurostat.csv")
PROCESSED_DATA_PATH = Path("data/processed/energy_features.csv")


def load_energy_prices(path: Path = RAW_DATA_PATH) -> pd.DataFrame:
    """
    Load raw energy price index data.
    """
    df = pd.read_csv(path, parse_dates=["date"])
    df = df.sort_values("date").set_index("date")

    return df


def add_energy_price_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create economically meaningful energy price features.

    Features:
    - month-over-month growth
    - year-over-year growth
    - log differences
    - rolling volatility
    """
    df = df.copy()

    # Month-over-month percentage change
    df["energy_mom"] = df["energy_price_index"].pct_change(1)

    # Year-over-year percentage change (most common in macro analysis)
    df["energy_yoy"] = df["energy_price_index"].pct_change(12)

    # Log difference (approx. continuous growth rate)
    df["energy_log_diff"] = pd.Series(np.log(df["energy_price_index"])).diff().values

    # Rolling 12-month volatility of MoM changes
    df["energy_vol_12m"] = df["energy_mom"].rolling(window=12).std()

    return df


def validate_features(df: pd.DataFrame) -> None:
    """
    Basic sanity checks to ensure feature integrity.
    """
    if not df.index.is_monotonic_increasing:
        raise ValueError("Date index is not monotonic increasing")

    if not df.index.is_unique:
        raise ValueError("Date index contains duplicates")

    if df["energy_price_index"].isna().any():
        raise ValueError("Missing values in energy_price_index")

    # Expect NaNs only from differencing / rolling windows
    min_expected_nans = 12
    if df.isna().sum().max() < min_expected_nans:
        raise ValueError("Unexpected NaN pattern in engineered features")


def save_features(df: pd.DataFrame, path: Path = PROCESSED_DATA_PATH) -> None:
    """
    Save processed feature set.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path)


def main() -> None:
    df = load_energy_prices()
    df = add_energy_price_features(df)
    validate_features(df)
    save_features(df)


if __name__ == "__main__":
    main()
