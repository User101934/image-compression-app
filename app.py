from flask import Flask, render_template, request, send_file
from PIL import Image
import boto3
import os
import io
import traceback

app = Flask(__name__)

# AWS Configuration
S3_BUCKET = "image-compression-srs"   # your bucket name
S3_REGION = "us-east-1"               # your region

s3 = boto3.client(
    's3',
    aws_access_key_id=os.getenv('AWS_ACCESS_KEY_ID'),
    aws_secret_access_key=os.getenv('AWS_SECRET_ACCESS_KEY'),
    region_name=S3_REGION
)

@app.route('/')
def index():
    return render_template('index.html', output_image=None)

@app.route('/compress', methods=['POST'])
def compress_image():
    try:
        if 'image' not in request.files:
            return "No file uploaded", 400

        file = request.files['image']
        if file.filename == '':
            return "No selected file", 400

        # Open and compress the image
        image = Image.open(file.stream).convert("RGB")
        img_io = io.BytesIO()
        image.save(img_io, format='JPEG', optimize=True, quality=50)
        img_io.seek(0)

        # Upload to S3
        compressed_name = f"compressed_{file.filename}"
        s3.upload_fileobj(img_io, S3_BUCKET, compressed_name, ExtraArgs={'ContentType': 'image/jpeg'})

        print(f"✅ Uploaded {compressed_name} to {S3_BUCKET}")
        # Pass only the filename to template
        return render_template('index.html', output_image=compressed_name)

    except Exception as e:
        print("❌ Error:", str(e))
        traceback.print_exc()
        return f"Error processing image: {str(e)}", 500

@app.route('/download/<filename>')
def download(filename):
    try:
        file_obj = s3.get_object(Bucket=S3_BUCKET, Key=filename)
        return send_file(
            io.BytesIO(file_obj['Body'].read()),
            mimetype='image/jpeg',
            as_attachment=True,
            download_name=filename
        )
    except Exception as e:
        print("❌ Download error:", str(e))
        return f"Error downloading: {str(e)}", 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
