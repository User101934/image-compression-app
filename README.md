# Image Compression App

A Flask-based web application that allows users to **upload images**, compress them, and download the compressed version. The app is fully integrated with **AWS S3** for storing compressed images and is **Dockerized** for easy deployment.

---

## Features

- Upload an image from your computer.
- Compress images using **PIL (Python Imaging Library)** with quality optimization.
- Compressed images are uploaded to **AWS S3**.
- Download compressed images directly from the app.
- Dockerized for quick deployment.
- Auto-starts on EC2 instance boot using Docker restart policy.

---

## Tech Stack

- **Backend**: Python, Flask
- **Image Processing**: PIL (Python Imaging Library)
- **Storage**: AWS S3
- **Containerization**: Docker
- **Deployment**: AWS EC2

---

## Prerequisites

- AWS account with an S3 bucket.
- IAM user with **access key and secret key** for S3.
- Docker installed on your machine or EC2.
- Python 3.x (if running outside Docker).

---

## Project Structure

image-compression-app/
│
├── app.py # Main Flask application
├── Dockerfile # Docker build instructions
├── requirements.txt # Python dependencies
├── templates/
│ └── index.html # HTML UI template
├── static/ # Optional: CSS/JS/images
└── README.md # This file

yaml
Copy code

---

## Local Setup (without Docker)

1. Clone the repo or copy project to your machine.
2. Install dependencies:

```bash
pip install -r requirements.txt
Set AWS credentials as environment variables:

bash
Copy code
export AWS_ACCESS_KEY_ID=<your_access_key>
export AWS_SECRET_ACCESS_KEY=<your_secret_key>
Run Flask app:

bash
Copy code
python app.py
Open browser:

arduino
Copy code
http://localhost:5000/
Docker Setup
Build Docker image:

bash
Copy code
docker build -t image-compression-app .
Run Docker container:

bash
Copy code
docker run -d \
  --restart unless-stopped \
  -p 80:5000 \
  -e AWS_ACCESS_KEY_ID=<your_access_key> \
  -e AWS_SECRET_ACCESS_KEY=<your_secret_key> \
  --name image-compression-app \
  image-compression-app
Access app in browser:

cpp
Copy code
http://<EC2_PUBLIC_IP>/
--restart unless-stopped ensures the app automatically starts on EC2 boot.

AWS EC2 Deployment Steps
Launch an EC2 instance (Amazon Linux 2 or Ubuntu).

Install Docker:

bash
Copy code
sudo yum update -y
sudo amazon-linux-extras install docker -y
sudo service docker start
sudo usermod -a -G docker ec2-user
Copy project to EC2:

bash
Copy code
scp -i "<path_to_pem>" -r ./image-compression-app ec2-user@<EC2_PUBLIC_IP>:/home/ec2-user/
SSH into EC2:

bash
Copy code
ssh -i "<path_to_pem>" ec2-user@<EC2_PUBLIC_IP>
cd image-compression-app
Build and run Docker container as shown above.