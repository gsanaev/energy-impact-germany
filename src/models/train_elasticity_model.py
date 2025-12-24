from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error


DATA_PATH = Path("data/processed/merged_time_series.csv")
OUTPUT_DIR = Path("data/processed/models")


TARGET_COL = "industrial_production"
FEATURE_COLS = [
    "energy_price_yoy",
]


def load_data() -> pd.DataFrame:
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Required input file not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH, parse_dates=["date"])
    df = df.sort_values("date")

    return df


def prepare_xy(df: pd.DataFrame):
    missing = set(FEATURE_COLS + [TARGET_COL]) - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    X = df[FEATURE_COLS].values
    y = df[TARGET_COL].values

    return X, y


def train_model(X: np.ndarray, y: np.ndarray) -> LinearRegression:
    model = LinearRegression()
    model.fit(X, y)
    return model


def evaluate_model(model, X, y) -> dict:
    preds = model.predict(X)

    return {
        "r2": r2_score(y, preds),
        "mae": mean_absolute_error(y, preds),
    }


def save_results(model, metrics: dict) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    coef_df = pd.DataFrame(
        {
            "feature": FEATURE_COLS,
            "coefficient": model.coef_,
        }
    )

    coef_df.to_csv(OUTPUT_DIR / "elasticity_coefficients.csv", index=False)

    metrics_df = pd.DataFrame([metrics])
    metrics_df.to_csv(OUTPUT_DIR / "model_metrics.csv", index=False)


def main() -> None:
    df = load_data()
    X, y = prepare_xy(df)

    model = train_model(X, y)
    metrics = evaluate_model(model, X, y)

    save_results(model, metrics)

    print("Model training complete")
    print(metrics)


if __name__ == "__main__":
    main()
