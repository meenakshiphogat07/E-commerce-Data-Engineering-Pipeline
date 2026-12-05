from pathlib import Path
import boto3

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

s3_BUCKET = "ecommerce-data-pipeline-meenakshi"

s3_client = boto3.client(
    "s3",
    region_name="eu-north-1"
)

print("S3 client created successfully.")

def upload_file_to_s3(file_path: str, bucket_name: str, s3_key: str) -> None:
    """Upload a file to an S3 bucket."""
    try:
        s3_client.upload_file(file_path, bucket_name, s3_key)
        print(f"File {file_path} uploaded to {bucket_name}/{s3_key} successfully.")
    except Exception as e:
        print(f"Error uploading file to S3: {e}")
        raise


def list_s3_files(bucket_name: str) -> None:
    """List files in the specified S3 bucket."""
    try:
        response = s3_client.list_objects_v2(Bucket=bucket_name)
        if 'Contents' in response:
            for obj in response['Contents']:
                print(f"File: {obj['Key']}, Size: {obj['Size']} bytes")
        else:
            print("No files found in the bucket.")
    except Exception as e:
        print(f"Error listing files in S3 bucket: {e}")
        raise

def main() -> None:
    raw_file= PROJECT_ROOT / "data" / "raw" / "Online Retail.xlsx"
    processed_file= PROJECT_ROOT / "data" / "processed" / "retail_cleaned.parquet"

    # Upload the raw file to S3
    upload_file_to_s3(str(raw_file), s3_BUCKET, "raw/Online Retail.xlsx")

    # Upload the processed file to S3
    upload_file_to_s3(str(processed_file), s3_BUCKET, "processed/retail_cleaned.parquet")

    list_s3_files(s3_BUCKET)

if __name__ == "__main__":
    main()    