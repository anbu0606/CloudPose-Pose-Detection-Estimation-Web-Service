#Base image: lightweight Python Version
FROM python:3.9-slim

#Setting working directory in the container
WORKDIR /app

#Installing required system dependencies for OpenCV
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx libglib2.0-0 \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

#Installing Python dependencies (fastapi, tensorflow, opencv)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#Copy necessary files to the container
COPY main.py pose_detection.py movenet-full-256.tflite ./

#Expose the port for the FastAPI service
EXPOSE 60007

#Command to run the FastAPI app with uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "60007"]
