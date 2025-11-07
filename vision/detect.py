
from ultralytics import YOLO

_model = None
def load_model():
    global _model
    if _model is None:
        _model = YOLO("yolov8n.pt")  # auto-download small weights
    return _model

def detect_objects(image):
    model = load_model()
    res = model(image, verbose=False)[0]
    out = []
    names = model.model.names if hasattr(model, 'model') else model.names
    for b in res.boxes:
        cls = int(b.cls[0])
        conf = float(b.conf[0])
        x1,y1,x2,y2 = map(lambda v:int(v), b.xyxy[0].tolist())
        out.append({"cls": names.get(cls, str(cls)), "conf": conf, "bbox": (x1,y1,x2,y2)})
    return out
