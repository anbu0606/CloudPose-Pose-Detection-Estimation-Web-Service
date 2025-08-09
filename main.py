from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import base64
import tempfile
import os
import time
import cv2
import numpy as np

from pose_detection import predict #using the predict methid from given pose_detection script

app = FastAPI() #Creating Fastapi

MODELPATH = "movenet-full-256.tflite" #Tensorflow

class ImageReq(BaseModel):
    id: str #Unique ID
    image: str  # base64 string

@app.post("/pose/json")
async def pose_estimation_json(req: ImageReq):
    try:
        start_proc = time.time()

        #Converting image to decode into base64
        img_data = base64.b64decode(req.image)
        npimg = np.frombuffer(img_data, np.uint8)
        img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

	#Saving into temp file
        temp_inp = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
        cv2.imwrite(temp_inp.name, img)
        temp_inp.close()

        temp_out = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
        temp_out.close()

        speedpre = time.time() - start_proc

       #Predicting keypoints using given predict function
        start_infer = time.time()
        keypoints = predict(MODELPATH, temp_inp.name, temp_out.name)
        speed_infer = time.time() - start_infer


        h, w = img.shape[:2]
        keypoints = keypoints[0]
        keypoints_out = [
            [int(x * w), int(y * h), round(float(c), 3)]
            for y, x, c in keypoints
        ]

        result = {
            "id": req.id,
            "count": 1,
            "boxes": [{"x": 0, "y": 0, "width": w, "height": h, "probability": 1.0}],
            "keypoints": [keypoints_out],
            "speed_preprocess": round(speedpre, 4),
            "speed_inference": round(speed_infer, 4),
            "speed_postprocess": 0.0
        }

	#Deleting the temp files to save memory
        os.unlink(temp_inp.name)
        os.unlink(temp_out.name)

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/pose/image")
async def pose_estimation_image(req: ImageReq):
    try:
        #Converting into base64
        img_data = base64.b64decode(req.image)
        npimg = np.frombuffer(img_data, np.uint8)
        img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

        if img is None:
            raise HTTPException(status_code=400, detail="Image decoding failed.")

        #Saving into the temp file
        temp_inp = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
        cv2.imwrite(temp_inp.name, img)
        temp_inp.close()

        temp_out = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
        temp_out.close()

	#using the predict function from pose detection
        _ = predict(MODELPATH, temp_inp.name, temp_out.name)

        with open(temp_out.name, "rb") as f:
            annotated_b64 = base64.b64encode(f.read()).decode("utf-8")

        os.unlink(temp_inp.name)
        os.unlink(temp_out.name)

        return {
            "id": req.id,
            "annotated_image": annotated_b64
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
