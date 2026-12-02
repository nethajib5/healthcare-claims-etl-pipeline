
import pandas as pd
import numpy as np
import random

from datetime import datetime, timedelta
from pathlib import Path

# ----------------------------------
# 1. CONFIGURATION
# ----------------------------------

random.seed(42)
np.random.seed(42)

N_CLAIMS = 50000
N_MEMBERS = 5000
N_PROVIDERS = 300

# Project data folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"

DATA_DIR.mkdir(parents=True, exist_ok=True)

print("Starting Healthcare Claims Data Generation...")

# ----------------------------------
# 2. GENERATE MEMBERS
# ----------------------------------

members = pd.DataFrame({
    "member_id": [
        f"M{i:05d}" for i in range(N_MEMBERS)
    ],
    "gender": np.random.choice(
        ["M", "F"], N_MEMBERS
    ),
    "birth_year": np.random.randint(
        1940, 2015, N_MEMBERS
    ),
    "state": np.random.choice(
        ["TX", "CA", "NY", "FL", "OH", "IL"],
        N_MEMBERS
    )
})

# ----------------------------------
# 3. GENERATE PROVIDERS
# ----------------------------------

providers = pd.DataFrame({
    "provider_id": [
        f"P{i:04d}" for i in range(N_PROVIDERS)
    ],
    "specialty": np.random.choice(
        [
            "Cardiology",
            "Oncology",
            "Pediatrics",
            "Orthopedics",
            "General"
        ],
        N_PROVIDERS
    ),
    "state": np.random.choice(
        ["TX", "CA", "NY", "FL", "OH", "IL"],
        N_PROVIDERS
    )
})

# ----------------------------------
# 4. GENERATE CLAIMS
# ----------------------------------

start_date = datetime(2024, 1, 1)

icd_codes = [
    "E11.9", "I10", "J45.909",
    "C50.911", "M54.5", "Z00.00"
]

cpt_codes = [
    "99213", "99214", "93000",
    "80053", "71046"
]

claims = pd.DataFrame({
    "claim_id": [
        f"C{i:07d}" for i in range(N_CLAIMS)
    ],
    "member_id": np.random.choice(
        members["member_id"], N_CLAIMS
    ),
    "provider_id": np.random.choice(
        providers["provider_id"], N_CLAIMS
    ),
    "service_date": [
        (
            start_date +
            timedelta(days=random.randint(0, 365))
        ).strftime("%Y-%m-%d")
        for _ in range(N_CLAIMS)
    ],
    "diagnosis_code": np.random.choice(
        icd_codes, N_CLAIMS
    ),
    "procedure_code": np.random.choice(
        cpt_codes, N_CLAIMS
    ),
    "billed_amount": np.round(
        np.random.uniform(50, 5000, N_CLAIMS), 2
    )
})

claims["paid_amount"] = np.round(
    claims["billed_amount"] *
    np.random.uniform(0.3, 0.9, N_CLAIMS),
    2
)

claims["status"] = np.random.choice(
    ["PAID", "DENIED", "PENDING", "paid", "Denied"],
    N_CLAIMS,
    p=[0.55, 0.15, 0.1, 0.1, 0.1]
)

# ----------------------------------
# 5. INJECT DATA QUALITY ISSUES
# ----------------------------------

# Add 500 duplicate claims
duplicates = claims.sample(
    500, random_state=1
)

claims = pd.concat(
    [claims, duplicates],
    ignore_index=True
)

# 400 missing member IDs
claims.loc[
    claims.sample(400, random_state=2).index,
    "member_id"
] = None

# 300 negative paid amounts
claims.loc[
    claims.sample(300, random_state=3).index,
    "paid_amount"
] *= -1

# 200 invalid dates
claims.loc[
    claims.sample(200, random_state=4).index,
    "service_date"
] = "2099-99-99"

# ----------------------------------
# 6. SAVE CSV FILES
# ----------------------------------

claims.to_csv(
    DATA_DIR / "claims.csv",
    index=False
)

members.to_csv(
    DATA_DIR / "members.csv",
    index=False
)

providers.to_csv(
    DATA_DIR / "providers.csv",
    index=False
)

# ----------------------------------
# 7. GENERATION SUMMARY
# ----------------------------------

print("\nDATA GENERATION COMPLETED!")

print("Claims records:", len(claims))
print("Members records:", len(members))
print("Providers records:", len(providers))

print("\nFiles saved successfully in:", DATA_DIR)
