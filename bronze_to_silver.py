
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from azure.storage.blob import BlobServiceClient

load_dotenv()

CONNECTION_STRING = os.getenv(
    "AZURE_STORAGE_CONNECTION_STRING"
)

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"

BRONZE = "bronze"
SILVER = "silver"

FILES = [
    "claims.csv",
    "members.csv",
    "providers.csv"
]

def transform_data():

    if not CONNECTION_STRING:
        raise ValueError("Azure connection string missing")

    service = BlobServiceClient.from_connection_string(
        CONNECTION_STRING
    )

    for filename in FILES:

        print(f"\nProcessing {filename}...")

        bronze_blob = service.get_blob_client(
            container=BRONZE,
            blob=filename
        )

        data = bronze_blob.download_blob().readall()

        from io import BytesIO
        df = pd.read_csv(BytesIO(data))

        print("Original records:", len(df))

        # Remove duplicate records
        df = df.drop_duplicates()

        # Remove records without primary identifiers
        if "claim_id" in df.columns:
            df = df.dropna(subset=["claim_id"])

        # Standardize column names
        df.columns = (
            df.columns.str.strip().str.lower()
        )

        print("Clean records:", len(df))

        # Upload cleaned data to Silver
        silver_blob = service.get_blob_client(
            container=SILVER,
            blob=filename
        )

        output = df.to_csv(index=False).encode("utf-8")

        silver_blob.upload_blob(
            output,
            overwrite=True
        )

        print(f"Uploaded to Silver: {filename}")

    print("\nBRONZE TO SILVER COMPLETED!")

if __name__ == "__main__":
    transform_data()