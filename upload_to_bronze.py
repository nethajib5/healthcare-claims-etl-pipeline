import os
from pathlib import Path

from dotenv import load_dotenv
from azure.storage.blob import BlobServiceClient

# Load environment variables
load_dotenv()

CONNECTION_STRING = os.getenv(
    "AZURE_STORAGE_CONNECTION_STRING"
)

CONTAINER_NAME = "bronze"

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"

# CSV files
FILES = [
    "claims.csv",
    "members.csv",
    "providers.csv"
]


def upload_files():

    if not CONNECTION_STRING:
        raise ValueError("Azure connection string not found!")

    # Connect to Azure Blob Storage
    blob_service_client = (
        BlobServiceClient.from_connection_string(
            CONNECTION_STRING
        )
    )

    container_client = (
        blob_service_client.get_container_client(
            CONTAINER_NAME
        )
    )

    print("Connected to Azure Blob Storage!")

    for filename in FILES:

        file_path = DATA_DIR / filename

        if not file_path.exists():
            print(f"File not found: {filename}")
            continue

        blob_client = container_client.get_blob_client(
            filename
        )

        with open(file_path, "rb") as data:
            blob_client.upload_blob(
                data,
                overwrite=True
            )

        print(f"Uploaded successfully: {filename}")

    print("\nBRONZE UPLOAD COMPLETED!")


if __name__ == "__main__":
    upload_files()