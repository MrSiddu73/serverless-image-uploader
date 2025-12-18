import boto3
import os
import io
from PIL import Image

s3 = boto3.client('s3')
sns = boto3.client('sns')

SNS_TOPIC_ARN = os.environ['SNS_TOPIC_ARN']

def lambda_handler(event, context):

    if 'Records' not in event:
        print("Invalid event structure:", event)
        return

    record = event['Records'][0]
    bucket = record['s3']['bucket']['name']
    key = record['s3']['object']['key']

    if not key.startswith('uploads/'):
        print("Not an upload event:", key)
        return

    if not key.lower().endswith(('.jpg', '.jpeg', '.png')):
        print("Unsupported file type:", key)
        return

    response = s3.get_object(Bucket=bucket, Key=key)
    image = Image.open(response['Body'])

    image.thumbnail((300, 300))

    buffer = io.BytesIO()
    image.save(buffer, format=image.format)
    buffer.seek(0)

    new_key = key.replace('uploads/', 'processed/')

    s3.put_object(
        Bucket=bucket,
        Key=new_key,
        Body=buffer,
        ContentType=response['ContentType']
    )

    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject="Image Upload Successful",
        Message=f"Your image {key} was uploaded and resized successfully."
    )

    return {
        "status": "success",
        "processedKey": new_key
    }
