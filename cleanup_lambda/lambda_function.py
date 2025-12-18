import boto3
import time
import os

s3 = boto3.client('s3')

BUCKET_NAME = os.environ['BUCKET_NAME']
MAX_AGE_SECONDS = 7 * 24 * 60 * 60  # 7 days

def lambda_handler(event, context):
    now = time.time()

    response = s3.list_objects_v2(Bucket=BUCKET_NAME)
    if 'Contents' not in response:
        return

    for obj in response['Contents']:
        age = now - obj['LastModified'].timestamp()
        if age > MAX_AGE_SECONDS:
            s3.delete_object(
                Bucket=BUCKET_NAME,
                Key=obj['Key']
            )
