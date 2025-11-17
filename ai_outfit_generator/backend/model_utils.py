import cv2
import numpy as np

def analyze_outfit(img, model):
    results = model(img, verbose=False)

    items = []
    proportions = {}

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            xyxy = box.xyxy[0].cpu().numpy().astype(int)
            x1, y1, x2, y2 = xyxy

            if cls == 0:
                person = img[y1:y2, x1:x2]

                outfit_score = score_outfit(person)
                body_shape = detect_body_shape(person)
                proportions = analyze_proportions(person)
                items = detect_clothing_items(r)

                return {
                    "outfit_score": outfit_score,
                    "body_shape": body_shape,
                    "proportions": proportions,
                    "items": items
                }

    return {
        "outfit_score": 0,
        "body_shape": "Not detected",
        "proportions": {},
        "items": []
    }

def score_outfit(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    brightness = np.mean(gray)
    color_std = np.std(img)
    score = int(np.clip(brightness * 0.4 + color_std * 0.6, 0, 100))
    return score

def detect_body_shape(img):
    # placeholder logic
    return "Rectangle"

def analyze_proportions(img):
    return {
        "shoulder_to_hip": 1.05,
        "torso_length": 0.45,
        "leg_proportion": 0.55
    }

def detect_clothing_items(result):
    # placeholder for clothing item detection
    return ["shirt", "pants"]
