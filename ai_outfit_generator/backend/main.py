from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import cv2
import numpy as np
from ultralytics import YOLO
from model_utils import analyze_outfit

# ---------------------------
# SINGLE APP INSTANCE
# ---------------------------
app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------
# YOLO MODEL
# ---------------------------
model = YOLO("yolo/yolov8s.pt")

# ---------------------------
# FRONTEND STATIC SETUP
# ---------------------------
frontend_dir = Path(__file__).resolve().parents[1] / "frontend"
app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

@app.get("/")
def serve_home():
    return FileResponse(frontend_dir / "index.html")

# ---------------------------
# API ROUTE
# ---------------------------
@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    img_bytes = await file.read()
    nparr = np.frombuffer(img_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    if img is None:
        return {"error": "Failed to decode image"}

    # Run your outfit analysis function
    result = analyze_outfit(img, model)

    return result
