import json
import boto3
import os
import uuid

s3 = boto3.client('s3')

BUCKET_NAME = os.environ['BUCKET_NAME']

def lambda_handler(event, context):
    params = event.get('queryStringParameters') or {}
    filename = params.get('filename')
    content_type = params.get('contentType', 'image/jpeg')

    if not filename:
        filename = f"{uuid.uuid4()}.jpg"

    key = f"uploads/{filename}"

    upload_url = s3.generate_presigned_url(
        ClientMethod='put_object',
        Params={
            'Bucket': BUCKET_NAME,
            'Key': key,
            'ContentType': content_type
        },
        ExpiresIn=300
    )

    return {
        "statusCode": 200,
        "headers": {
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "GET",
            "Access-Control-Allow-Headers": "*"
        },
        "body": json.dumps({
            "uploadUrl": upload_url,
            "objectKey": key
        })
    }
