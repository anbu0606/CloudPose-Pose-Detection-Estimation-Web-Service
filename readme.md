# CloudPose – Pose Detection & Estimation Web Service

## 📌 Overview
**CloudPose** is a cloud-hosted, containerised **pose detection/estimation web service** developed using **FASTAPI**, deployed in a **Kubernetes cluster** on **Oracle Cloud Infrastructure (OCI)**.  
It allows users to send images to a RESTful API and receive:
- **JSON response** with detected key points and bounding boxes.
- **Annotated image** highlighting detected key points.

---

## 🎯 Key Features
- **Pose Estimation JSON API**
  - Accepts base64-encoded images.
  - Returns detected persons, bounding boxes, keypoints, and inference times.

- **Pose Estimation Annotated Image API**
  - Returns same detection results **plus** an annotated image in base64.

- **Dockerised Deployment**
  - Lightweight and optimised image build.
  - Portable and easy to deploy in any containerised environment.

- **Kubernetes Cluster Deployment**
  - 1 master node + 2 worker nodes (OCI VMs: 8GB RAM, 4 OCPUs each).
  - Pod scaling (1, 2, 4, 8 pods) with CPU (0.5 cores) and Memory (512MiB) limits.
  - Load balancing with Kubernetes Service and NodePort.

- **Load Testing with Locust**
  - Simulates concurrent API requests.
  - Collects performance metrics: Response Time, QPS, Error Rate.

---

## 🛠️ Technology Stack
- **Language & Framework**: Python + FASTAPI
- **Pose Estimation Models**: Pre-trained (model selection based on student ID allocation)
- **Containerisation**: Docker
- **Orchestration**: Kubernetes (Kubeadm)
- **Cloud Platform**: Oracle Cloud Infrastructure
- **Load Testing**: Locust
- **Libraries**: OpenCV, NumPy, Base64, Requests

---