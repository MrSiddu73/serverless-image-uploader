<p align="center">
  <img src="architecture/banner.png" alt="Serverless Image Uploader Banner" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/AWS-Cloud-orange?logo=amazonaws&logoColor=white" />
  <img src="https://img.shields.io/badge/Serverless-Architecture-blue?logo=serverless&logoColor=white" />
  <img src="https://img.shields.io/badge/AWS%20Lambda-Python-yellow?logo=awslambda&logoColor=white" />
  <img src="https://img.shields.io/badge/Amazon%20S3-Storage-green?logo=amazons3&logoColor=white" />
  <img src="https://img.shields.io/badge/Amazon%20SNS-Notifications-red?logo=amazonaws&logoColor=white" />
  <img src="https://img.shields.io/badge/API%20Gateway-HTTP%20API-purple?logo=amazonaws&logoColor=white" />
  <img src="https://img.shields.io/badge/EventBridge-Scheduler-blueviolet?logo=amazonaws&logoColor=white" />
  <img src="https://img.shields.io/badge/Python-3.9-blue?logo=python&logoColor=white" />
</p>

# Serverless Image Uploader with Notifications

## 📌 Project Overview
A serverless AWS application that allows users to securely upload images using presigned URLs.
The images are automatically processed and resized using AWS Lambda and notifications are sent via SNS.

## 🏗 Architecture
- API Gateway – Public endpoint
- Lambda – Presigned URL generator
- S3 – Image storage
- Lambda – Image processing (resize/validate)
- SNS – Email notification
- EventBridge – Scheduled cleanup
- CloudWatch – Logs and monitoring

## 🔄 Workflow
1. User requests presigned upload URL via API Gateway
2. Lambda generates temporary S3 upload URL
3. User uploads image to S3 using PUT
4. S3 triggers Lambda for image processing
5. Processed image stored in S3
6. SNS email notification sent

## 🔐 Security
- S3 bucket is private
- Uploads use presigned URLs
- IAM least privilege applied
- No credentials stored in code

## 🛠 Tech Stack
- AWS Lambda (Python)
- Amazon S3
- Amazon SNS
- Amazon API Gateway
- Amazon EventBridge
- CloudWatch Logs

## 📸 Demo
- Image uploaded to `uploads/`
- Resized image stored in `processed/`
- Email notification sent

## 🚀 How to Test
1. Call API Gateway endpoint to generate upload URL
2. Upload image using curl PUT request
3. Verify processed image and email notification

## 📚 Learning Outcome
- Serverless architecture
- Event-driven AWS services
- Secure S3 uploads
- Debugging using CloudWatch

---

👤 **Author:** Siddu  
🎯 **Role Target:** AWS / DevOps / Cloud Engineer
