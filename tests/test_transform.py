
import pandas as pd

def test_duplicate_claim_ids_are_removed():
    df = pd.DataFrame({
        "claim_id": ["C001", "C002", "C002"],
        "paid_amount": [100, 200, 200]
    })

    result = df.drop_duplicates(subset=["claim_id"])

    assert result["claim_id"].is_unique

def test_negative_payments_are_detected():
    df = pd.DataFrame({
        "paid_amount": [100, -50, 200]
    })

    invalid = df[df["paid_amount"] < 0]

    assert len(invalid) == 1

def test_invalid_dates_are_detected():
    df = pd.DataFrame({
        "service_date": ["2024-01-10", "invalid-date"]
    })

    parsed = pd.to_datetime(df["service_date"], errors="coerce")

    assert parsed.isna().sum() == 1