import glob
import os
import base64
import json
import uuid
from locust import HttpUser, task, between

IMAGE_FOLDER = "inputfolder/"
images = glob.glob(os.path.join(IMAGE_FOLDER, "*.jpg"))
if not images:
    raise FileNotFoundError("Image not found!")

class PoseEstimationUser(HttpUser):
    wait_time = between(1, 8)

    def on_start(self):
        self.index = 0

    def get_next_image_payload(self):
        image_path = images[self.index]
        self.index = (self.index + 1) % len(images)

        with open(image_path, "rb") as img_file:
            encoded_img = base64.b64encode(img_file.read()).decode("utf-8")

        payload = {
            "id": str(uuid.uuid4()),
            "image": encoded_img
        }
        return payload

    @task(1)
    def send_pose_json_request(self):
        payload = self.get_next_image_payload()
        headers = {"Content-Type": "application/json"}
        self.client.post("/pose/json", data=json.dumps(payload), headers=headers)

    @task(1)
    def send_pose_image_request(self):
        payload = self.get_next_image_payload()
        headers = {"Content-Type": "application/json"}
        self.client.post("/pose/image", data=json.dumps(payload), headers=headers)
