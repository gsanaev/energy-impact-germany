from pathlib import Path
import requests
import pandas as pd


BASE_URL = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data"
DATASET = "prc_hicp_midx"
COUNTRY = "DE"
COICOP = "CP045"  # Energy
FREQUENCY = "M"


def download_energy_prices() -> pd.DataFrame:
    """
    Download monthly HICP energy price index for Germany from Eurostat.
    Ensures only one consistent series is returned.
    """
    params = {
        "geo": COUNTRY,
        "coicop": COICOP,
        "freq": FREQUENCY,
    }

    response = requests.get(f"{BASE_URL}/{DATASET}", params=params)
    response.raise_for_status()
    data = response.json()

    # --- Time mapping ---
    time_index = data["dimension"]["time"]["category"]["index"]
    time_labels = {v: k for k, v in time_index.items()}

    # --- Identify unit dimension ---
    unit_dim = data["dimension"].get("unit")
    if unit_dim is None:
        raise ValueError("Expected 'unit' dimension not found in Eurostat response")

    unit_index = unit_dim["category"]["index"]

    # Select the FIRST unit deterministically
    selected_unit_pos = list(unit_index.values())[0]

    # --- Extract values belonging ONLY to the selected unit ---
    values = {}
    for key, value in data["value"].items():
        key = int(key)

        # Eurostat encodes multidimensional positions as linear indices
        if key % len(unit_index) == selected_unit_pos:
            values[key // len(unit_index)] = value

    # --- Build DataFrame ---
    df = pd.DataFrame.from_dict(
        values, orient="index", columns=["energy_price_index"]
    )

    df.index = df.index.map(time_labels)
    df.index = pd.to_datetime(df.index, format="%Y-%m")
    df = df.sort_index()

    df.index.name = "date"

    return df


def save_raw_data(df: pd.DataFrame) -> None:
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "energy_prices_eurostat.csv"
    df.to_csv(output_path)


def main() -> None:
    df = download_energy_prices()
    save_raw_data(df)


if __name__ == "__main__":
    main()
