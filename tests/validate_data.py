
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"

# Load datasets
claims = pd.read_csv(DATA_DIR / "claims.csv")
members = pd.read_csv(DATA_DIR / "members.csv")
providers = pd.read_csv(DATA_DIR / "providers.csv")

print("\n========== DATA QUALITY REPORT ==========\n")

# 1. Record counts
print("1. RECORD COUNTS")
print("Claims:", len(claims))
print("Members:", len(members))
print("Providers:", len(providers))

# 2. Duplicate claims
print("\n2. DUPLICATE CLAIMS")
print("Duplicate claim IDs:",
      claims["claim_id"].duplicated().sum())

# 3. Missing values
print("\n3. MISSING VALUES")
print(claims.isnull().sum())

# 4. Negative paid amounts
print("\n4. NEGATIVE PAID AMOUNTS")
print((claims["paid_amount"] < 0).sum())

# 5. Invalid service dates
print("\n5. INVALID SERVICE DATES")

parsed_dates = pd.to_datetime(
    claims["service_date"],
    errors="coerce"
)

print("Invalid dates:", parsed_dates.isnull().sum())

# 6. Referential integrity
print("\n6. REFERENTIAL INTEGRITY")

valid_members = set(members["member_id"])
valid_providers = set(providers["provider_id"])

invalid_members = (
    claims["member_id"].notna()
    & ~claims["member_id"].isin(valid_members)
).sum()

invalid_providers = (
    ~claims["provider_id"].isin(valid_providers)
).sum()

print("Invalid member references:", invalid_members)
print("Invalid provider references:", invalid_providers)

# 7. Status distribution
print("\n7. CLAIM STATUS DISTRIBUTION")
print(claims["status"].value_counts())

print("\n========== VALIDATION COMPLETED ==========")
