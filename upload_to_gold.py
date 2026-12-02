import os
from pathlib import Path
from dotenv import load_dotenv
from azure.storage.blob import BlobServiceClient

# Load environment variables
load_dotenv()

CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
CONTAINER_NAME = "gold"

PROJECT_ROOT = Path(__file__).resolve().parent
GOLD_DIR = PROJECT_ROOT / "data" / "gold"

def upload_gold_files():
    if not CONNECTION_STRING:
        raise ValueError("Azure connection string not found in .env")

    blob_service_client = BlobServiceClient.from_connection_string(
        CONNECTION_STRING
    )

    container_client = blob_service_client.get_container_client(
        CONTAINER_NAME
    )

    for file_path in GOLD_DIR.glob("*.csv"):
        blob_client = container_client.get_blob_client(file_path.name)

        with open(file_path, "rb") as data:
            blob_client.upload_blob(data, overwrite=True)

        print(f"Uploaded successfully: {file_path.name}")

    print("GOLD UPLOAD COMPLETED!")

if __name__ == "__main__":
    upload_gold_files()