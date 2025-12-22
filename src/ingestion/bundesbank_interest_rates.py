from pathlib import Path
import requests
import pandas as pd


BASE_URL = "https://api.statistiken.bundesbank.de/rest/data"
DATASET = "BBK01"
SERIES_KEY = "SU0202"  # Short-term interest rate
FORMAT = "sdmx-json"


def download_interest_rates() -> pd.DataFrame:
    """
    Download short-term interest rates from the Bundesbank SDMX API.
    """
    url = f"{BASE_URL}/{DATASET}/{SERIES_KEY}"

    headers = {
        "Accept": "application/vnd.sdmx.data+json;version=1.0.0"
    }

    params = {
        "format": FORMAT
    }

    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()

    data = response.json()

    # --- Extract time dimension ---
    time_dim = data["structure"]["dimensions"]["observation"][0]
    time_values = [v["id"] for v in time_dim["values"]]

    # --- Extract observations ---
    observations = data["dataSets"][0]["observations"]

    records = []
    for key, value in observations.items():
        time_index = int(key.split(":")[0])
        records.append(
            {
                "date": time_values[time_index],
                "interest_rate": value[0],
            }
        )

    df = pd.DataFrame(records)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")

    return df


def save_raw_data(df: pd.DataFrame) -> None:
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "bundesbank_interest_rates.csv"
    df.to_csv(output_path, index=False)


def main() -> None:
    df = download_interest_rates()
    save_raw_data(df)


if __name__ == "__main__":
    main()
