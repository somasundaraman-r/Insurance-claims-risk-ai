# Insurance Claims Risk Assessment

A Python and Streamlit project that assigns review-priority scores to insurance claims by combining Isolation Forest anomaly scores with a set of explicit business rules.

The dashboard is intended to help an investigator inspect unusual claims. A high score is a screening signal, not a finding of fraud.

## How it works

1. Load insurance, employee and vendor records from the local `data/` directory.
2. Join related records and create claim, policy, incident and agent/vendor features.
3. Fit an Isolation Forest model to the processed claim population.
4. Convert its decision scores into a relative 0–100 anomaly scale for the scored batch.
5. Calculate a separate rule-based business-risk score.
6. Combine the scores and assign LOW, MEDIUM or HIGH review priority.
7. Explore the generated report in the Streamlit dashboard.

## Scoring

The current final score is calculated as:

```text
Final score = 0.70 × anomaly score + 0.30 × business risk score
```

The business rules consider claim-to-premium ratio, claim amount, reporting delay, selected missing information indicators and night-time incident timing.

| Risk level | Score |
|---|---:|
| HIGH | 75 or above |
| MEDIUM | 45 to below 75 |
| LOW | Below 45 |

The anomaly score is min-max normalized across the claims being scored. It is therefore relative to that batch and is not a calibrated probability. The final score is a prioritisation heuristic; it must not be interpreted as the probability that a claim is fraudulent.

## Project structure

```text
app/       Streamlit investigation dashboard
src/       Claim processing, anomaly detection, scoring and explanations
tests/     Automated tests
data/      Input CSV files (not included in this repository)
models/    Generated model artifacts (created when the pipeline runs)
reports/   Generated claim risk report (created when the pipeline runs)
```

## Required input files

Place the following source files in the `data/` directory:

- `insurance_data.csv`
- `employee_data.csv`
- `vendor_data.csv`

These files are not committed to this repository. Use only data that you are authorised to process, and remove direct identifiers and sensitive personal information before sharing any sample data.

## Setup

Python 3.10 or later is recommended. Create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Generate claim scores

Run from the repository root:

```powershell
python -m src.risk_scoring
```

The script writes `reports/claim_risk_scores.csv`. It also fits the anomaly detector during the scoring run. The current scoring module does not persist a reusable model artifact as part of this workflow.

## Launch the dashboard

```powershell
streamlit run app/main.py
```

The dashboard reads the generated report. If the source data is available, it can also join selected claim details for investigation.

## Run tests

```powershell
python -m pytest -q
```

## Important limitations

- The Isolation Forest is trained on the available claim population without verified fraud labels.
- The normalized anomaly score is batch-relative and changes when the scored population changes.
- Business rules and score weights are manually specified heuristics.
- The current implementation does not establish fraud, estimate calibrated fraud probability or replace human investigation.
- SHAP explanations describe contributions to the anomaly model output; they do not establish causal reasons or prove misconduct.
- Data leakage and time-based validation should be assessed before using this approach on claims from a later period.
- The project is a portfolio demonstration, not a production claims decision system.

## Technology

Python, pandas, NumPy, scikit-learn, SHAP and Streamlit.
