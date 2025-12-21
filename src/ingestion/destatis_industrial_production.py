from pathlib import Path
import os
import requests
import pandas as pd


BASE_URL = "https://www-genesis.destatis.de/genesisWS/rest/2020/data/table"
TABLE_CODE = "42153-0001"  # Industrial production index
LANGUAGE = "en"


def download_industrial_production() -> pd.DataFrame:
    """
    Download monthly industrial production index for Germany from Destatis GENESIS.
    Requires GENESIS credentials via environment variables.
    """
    username = os.getenv("GENESIS_USERNAME")
    password = os.getenv("GENESIS_PASSWORD")

    if not username or not password:
        raise RuntimeError(
            "GENESIS_USERNAME and GENESIS_PASSWORD must be set as environment variables"
        )

    payload = {
        "username": username,
        "password": password,
        "tableCode": TABLE_CODE,
        "language": LANGUAGE,
        "format": "json",
        "compress": "false",
    }

    response = requests.post(BASE_URL, data=payload)
    response.raise_for_status()

    data = response.json()

    if "Object" not in data:
        raise ValueError("Unexpected GENESIS response structure")

    records = data["Object"]["Content"]

    df = pd.DataFrame(records)

    return df


def save_raw_data(df: pd.DataFrame) -> None:
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "industrial_production_destatis_raw.csv"
    df.to_csv(output_path, index=False)


def main() -> None:
    df = download_industrial_production()
    save_raw_data(df)


if __name__ == "__main__":
    main()
