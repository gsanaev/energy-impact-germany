# Energy Price Impact on German Industry
**An End-to-End Machine Learning & Economic Analysis Pipeline**

## 📌 Project Overview

Energy prices play a critical role in the competitiveness of German industry.  
This project analyzes **how changes in energy prices affect industrial production across German sectors**, with a focus on **interpretability, robustness, and real business relevance**.

Using **official German and European data sources**, this project builds an **end-to-end, reproducible data science pipeline** that:

- quantifies sector-level energy price elasticities  
- ranks industries by energy-related risk  
- simulates production impacts under energy price shock scenarios  

The project is designed to reflect how data science is applied in practice in Germany: economically grounded, transparent, and decision-oriented.

---

## 🎯 Business Problem

**Core question:**

> *How sensitive is German industrial production to energy price changes, and which sectors are most at risk under rising energy costs?*

### Why this matters
- German industry is energy-intensive and export-oriented  
- Energy price shocks affect production planning, profitability, and policy decisions  
- Decision-makers require **interpretable estimates**, not only predictions  

---

## 👥 Stakeholders

- Industrial firms (manufacturing, chemicals, metals)
- Energy-intensive SMEs (Mittelstand)
- Policymakers and economic analysts
- Investors and risk analysts

---

## 📊 Data Sources (API-Based, Official)

All datasets are downloaded programmatically via public APIs.

| Dataset | Provider | Frequency | Purpose |
|------|--------|----------|--------|
| Industrial Production Index (by sector, NACE) | Destatis (GENESIS) | Monthly | Target variable |
| Energy Price Index (HICP – Energy) | Eurostat | Monthly | Main explanatory variable |
| Wholesale Energy Prices | Bundesbank (SDMX) | Monthly | Sensitivity analysis |
| Interest Rates | ECB / Bundesbank | Monthly | Macro control |
| Core Inflation (excl. energy) | Destatis / Eurostat | Monthly | Macro control |

**Time coverage:** 2010 – latest available  
**Frequency:** Monthly  

---

## 🧠 Analytical Approach

The project follows a structured, production-style pipeline:

1. Business problem definition  
2. Metric design (business and ML)  
3. Feature engineering  
4. Feature selection  
5. Modeling  
6. Analytical reporting  

---

## 📐 Metrics

### Business Metrics
- **Energy price elasticity of production** (per sector)
- **Expected production loss** under +10% / +20% energy price shocks
- **Sector risk score** combining elasticity and volatility
- **Stability of estimates across economic regimes**

### Machine Learning Metrics
- MAE / RMSE (regression)
- Coefficient stability across time splits
- SHAP-based feature importance (for non-linear models)

---

## 🧩 Feature Engineering (Overview)

Feature groups include:

- **Energy price dynamics:** levels, YoY changes, lags, volatility  
- **Production dynamics:** lags, growth rates, rolling trends  
- **Macro controls:** interest rates, core inflation  
- **Structural features:** sector identifiers, energy intensity proxy  
- **Interaction terms:** energy prices × sector characteristics  

All features are time-aware to prevent data leakage.

---

## 🧪 Feature Selection Strategy

Feature selection prioritizes **stability and interpretability**:

1. Economic domain filtering  
2. Correlation and multicollinearity control (VIF)  
3. Regularized models (Elastic Net)  
4. Stability checks across pre- and post-2020 periods  
5. SHAP-based validation  

---

## 🤖 Models

### Explainability & Sensitivity (Primary Focus)
- Linear Regression (baseline)
- Elastic Net (regularized)
- Gradient Boosting (benchmark for non-linear effects)

### Validation
- **Time-based cross-validation only**
- No random train–test splits

---

## 📈 Outputs & Reports

The pipeline produces decision-ready analytical artifacts.

### Key Tables
- `sector_energy_elasticities.csv`
- `sector_risk_ranking.csv`
- `energy_shock_scenarios.csv`
- `model_stability.csv`

### Visualizations
- Energy elasticity by sector (with confidence intervals)
- Scenario impact charts (+10% / +20% energy shocks)
- SHAP summary plots (optional)

All outputs are stored under the `reports/` directory.

---

## 🗂 Project Structure

```text
energy-impact-germany/
│
├── data/
│   ├── raw/                # downloaded, immutable data
│   └── processed/          # cleaned & feature-ready data
│
├── src/
│   ├── ingestion/          # API data download
│   ├── features/           # feature engineering & selection
│   ├── models/             # training & evaluation
│   └── reports/            # analytical outputs
│
├── reports/
│   ├── figures/
│   └── *.csv
│
├── pyproject.toml
├── README.md
```

## ⚙️ Reproducibility & Tooling
- Python environment managed with `uv`
- Modular, script-based pipeline
- Clear separation of raw and processed data
- Deterministic model artifacts

Example commands:
```bash
uv run python -m src.ingestion.download_all
uv run python -m src.models.train
uv run python -m src.reports.generate_all
```

## 📌 Key Findings (Example)
- Energy-intensive sectors such as **chemicals and metals** exhibit the highest sensitivity to energy price increases.
- A **20% energy price shock** is associated with production declines of up to 4–5% in the most exposed sectors.
- Estimated elasticities remain **stable across pre- and post-2020 periods**, supporting robustness.

## ⚠️ Limitations
- Sector-level analysis only (no firm-level data)
- Reduced-form relationships rather than structural causal identification
- External demand effects approximated via macro controls

## 🔭 Next Steps
- Extend analysis to firm-level data (if available)
- Incorporate international energy price scenarios
- Add a lightweight interactive reporting layer (e.g. Streamlit)

## 🧑‍💼 Why This Project

This project demonstrates:
- use of **official German economic data**
- strong **business framing**
- emphasis on **interpretable machine learning**
- production-style engineering and reproducibility

It is intended as a portfolio project for **Data Scientist / Data Analyst roles**, particularly in the German market.
