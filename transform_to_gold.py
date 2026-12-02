
import pandas as pd
from pathlib import Path


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent

SILVER_DIR = PROJECT_ROOT / "data" 
GOLD_DIR = PROJECT_ROOT / "data" / "gold"

GOLD_DIR.mkdir(parents=True, exist_ok=True)


# Load Silver datasets
claims = pd.read_csv(SILVER_DIR / "claims.csv")
members = pd.read_csv(SILVER_DIR / "members.csv")
providers = pd.read_csv(SILVER_DIR / "providers.csv")

gold_claims = claims.drop_duplicates(subset=["claim_id"])


# Remove exact duplicate rows
claims = claims.drop_duplicates().copy()

# Identify duplicate claim IDs
duplicate_claims = claims[
    claims["claim_id"].duplicated(keep=False)
].copy()

# Identify conflicting claim IDs
check_columns = [
    col for col in claims.columns
    if col != "claim_id"
]

conflicting_ids = (
    duplicate_claims
    .groupby("claim_id")[check_columns]
    .nunique(dropna=False)
    .gt(1)
    .any(axis=1)
)

conflicting_ids = conflicting_ids[
    conflicting_ids
].index

# Quarantine conflicting claims
quarantined_claims = duplicate_claims[
    duplicate_claims["claim_id"].isin(conflicting_ids)
].copy()

# Save quarantined claims
QUARANTINE_DIR = PROJECT_ROOT / "data" / "quarantine"

QUARANTINE_DIR.mkdir(
    parents=True,
    exist_ok=True
)

quarantined_claims.to_csv(
    QUARANTINE_DIR / "conflicting_claims.csv",
    index=False
)

print("QUARANTINE FILE SAVED SUCCESSFULLY")

# Keep valid claims
valid_claims = claims[
    ~claims["claim_id"].isin(conflicting_ids)
].copy()

# Remove remaining duplicate claim IDs
valid_claims = valid_claims.drop_duplicates(
    subset=["claim_id"]
)

print("CONFLICTING CLAIM IDS:", len(conflicting_ids))
print("QUARANTINED ROWS:", len(quarantined_claims))
print("VALID CLAIMS:", len(valid_claims))


# Separate valid and invalid claims

missing_member_claims = claims[
    claims["member_id"].isna()
].copy()

valid_claims = valid_claims[
    claims["member_id"].notna()
].copy()

# Create quarantine folder
QUARANTINE_DIR = PROJECT_ROOT / "data" / "quarantine"
QUARANTINE_DIR.mkdir(parents=True, exist_ok=True)

# Save rejected records
missing_member_claims.to_csv(
    QUARANTINE_DIR / "missing_member_claims.csv",
    index=False
)

# Join valid claims with member and provider details

gold_claims = valid_claims.merge(
    members,
    on="member_id",
    how="left"
).merge(
    providers,
    on="provider_id",
    how="left"
)

print("VALID CLAIMS:", len(valid_claims))
print("QUARANTINED CLAIMS:", len(missing_member_claims))
print("GOLD CLAIMS:", len(gold_claims))


# Create financial analytics
gold_claims["claim_cost"] = gold_claims["billed_amount"]
gold_claims["claim_paid"] = gold_claims["paid_amount"]

# Provider-level analytics
provider_summary = gold_claims.groupby(
    "provider_id"
).agg(
    total_claims=("claim_id", "count"),
    total_billed=("billed_amount", "sum"),
    total_paid=("paid_amount", "sum")
).reset_index()

# Create Gold directory
GOLD_DIR.mkdir(parents=True, exist_ok=True)

# Save Gold datasets
gold_claims.to_csv(
    GOLD_DIR / "gold_claims.csv", index=False
)

provider_summary.to_csv(
    GOLD_DIR / "provider_summary.csv", index=False
)

print("GOLD LAYER TRANSFORMATION COMPLETED!")
print("Gold claims:", len(gold_claims))
print("Provider summaries:", len(provider_summary))


print("\n========== GOLD DATA QUALITY REPORT ==========")

print("Gold Claims:", len(gold_claims))
print("Provider Summary:", len(provider_summary))
print("Duplicate Claim IDs:",
      gold_claims["claim_id"].duplicated().sum())
print("Missing Claim IDs:",
      gold_claims["claim_id"].isna().sum())
print("Missing Member IDs:",
      gold_claims["member_id"].isna().sum())

print("\nGOLD TRANSFORMATION COMPLETED!")

