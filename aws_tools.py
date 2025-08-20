import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")

bucket_name = "insert here your bucket name"

def upload_file(file_path, bucket_name, object_name = None):

    if object_name is None:
        object_name = file_path

    try:
        s3.upload_file(file_path, bucket_name, object_name)
        print(f" Uploaded {file_path} to bucket {bucket_name}")

    except ClientError as e:

        print(f"Upload failed: {e}")

def download_file(bucket_name, object_name, destination_path):

    try:

        s3.download_file(bucket_name,object_name,destination_path)
        print(f"Downloaded {object_name} to {destination_path}")

    except ClientError as e:
        print(f"Download failed: {e}")

def delete_file(bucket_name, object_name):

    try:

        s3.delete_object(Bucket=bucket_name, Key=object_name)

        print(f"Deleted {object_name} from bucket {bucket_name}")

    except ClientError as e:

        print(f"Deletion failed: {e}")