
import os
from io import BytesIO
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from azure.storage.blob import BlobServiceClient

from pipeline_logger import logger

load_dotenv()

CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING")

PROJECT_ROOT = Path(__file__).resolve().parent

BRONZE = "bronze"
SILVER = "silver"

FILES = [
    "claims.csv",
    "members.csv",
    "providers.csv"
]

def transform_data():

    if not CONNECTION_STRING:
        raise ValueError("Azure connection string is missing")

    service = BlobServiceClient.from_connection_string(
        CONNECTION_STRING
    )

    for filename in FILES:

        try:
            logger.info(f"Processing file: {filename}")
            print(f"\nProcessing {filename}...")

            # Download from Bronze
            bronze_blob = service.get_blob_client(
                container=BRONZE,
                blob=filename
            )

            data = bronze_blob.download_blob().readall()

            df = pd.read_csv(BytesIO(data))

            original_count = len(df)
            print("Original records:", original_count)

            # Standardize column names
            df.columns = (
                df.columns
                .str.strip()
                .str.lower()
            )

            # Remove exact duplicate records
            df = df.drop_duplicates()

            # Remove records without claim_id
            if "claim_id" in df.columns:
                df = df.dropna(subset=["claim_id"])

            # Normalize status values
            if "status" in df.columns:
                df["status"] = (
                    df["status"]
                    .astype("string")
                    .str.strip()
                    .str.upper()
                )

            cleaned_count = len(df)

            print("Clean records:", cleaned_count)
            print("Removed records:", original_count - cleaned_count)

            # Upload to Silver
            silver_blob = service.get_blob_client(
                container=SILVER,
                blob=filename
            )

            output = df.to_csv(index=False).encode("utf-8")

            silver_blob.upload_blob(
                output,
                overwrite=True
            )

            logger.info(
                f"Successfully uploaded to Silver: {filename}"
            )

            print(f"Uploaded to Silver: {filename}")

        except Exception:
            logger.exception(f"Failed processing {filename}")
            raise

    print("\nBRONZE TO SILVER COMPLETED")
    logger.info("Bronze-to-Silver transformation completed")

if __name__ == "__main__":
    transform_data()