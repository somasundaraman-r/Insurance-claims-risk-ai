import pandas as pd
import pytest

from src.risk_scoring import (
    assign_risk_level,
    calculate_business_risk,
    calculate_final_risk_score,
)


def test_risk_level_boundaries():
    assert assign_risk_level(44.99) == "LOW"
    assert assign_risk_level(45) == "MEDIUM"
    assert assign_risk_level(74.99) == "MEDIUM"
    assert assign_risk_level(75) == "HIGH"


def test_final_score_uses_documented_weights_and_bounds():
    anomaly = pd.Series([0.0, 50.0, 100.0])
    business = pd.Series([100.0, 50.0, 100.0])

    result = calculate_final_risk_score(anomaly, business)

    assert result.tolist() == [30.0, 50.0, 100.0]


def test_final_score_is_clipped():
    result = calculate_final_risk_score(
        pd.Series([-10.0, 150.0]),
        pd.Series([0.0, 100.0]),
    )
    assert result.tolist() == [0.0, 100.0]


def test_business_risk_uses_documented_signals():
    claims = pd.DataFrame(
        {
            "CLAIM_TO_PREMIUM_RATIO": [600.0, 10.0],
            "CLAIM_AMOUNT": [80000.0, 1000.0],
            "REPORTING_DELAY_DAYS": [15.0, 0.0],
            "MISSING_AUTHORITY_CONTACT": [1, 0],
            "MISSING_VENDOR": [1, 0],
            "MISSING_EDUCATION": [1, 0],
            "IS_NIGHT_INCIDENT": [1, 0],
        }
    )

    scores = calculate_business_risk(claims)

    assert scores.iloc[0] > scores.iloc[1]
    assert scores.between(0, 100).all()
