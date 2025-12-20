from pathlib import Path
import requests
import pandas as pd

BASE_URL = "https://www-genesis.destatis.de/genesisWS/rest/2020/data/table"
TABLE_CODE = "42153-0001"  # Industrial production index
LANGUAGE = "en"


def download_industrial_production() -> pd.DataFrame:
    """
    Download monthly industrial production index for Germany
    from Destatis GENESIS.
    """
    payload = {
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

    rows = data["Object"]["Content"]

    df = pd.DataFrame(rows)

    return df


def clean_industrial_production(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and reshape GENESIS industrial production data.
    """
    df = df.rename(
        columns={
            "Zeit": "date",
            "Wert": "industrial_production_index",
        }
    )

    df["date"] = pd.to_datetime(df["date"], format="%Y%m")
    df["industrial_production_index"] = pd.to_numeric(
        df["industrial_production_index"], errors="coerce"
    )

    df = df[["date", "industrial_production_index"]]
    df = df.dropna().sort_values("date")

    return df


def save_raw_data(df: pd.DataFrame) -> None:
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "industrial_production_destatis.csv"
    df.to_csv(output_path, index=False)


def main() -> None:
    raw_df = download_industrial_production()
    clean_df = clean_industrial_production(raw_df)
    save_raw_data(clean_df)


if __name__ == "__main__":
    main()
