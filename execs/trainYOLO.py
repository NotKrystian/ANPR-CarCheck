from ultralytics import YOLO

model = YOLO("./yolo11n.pt")

results = model.train(data="./data/data.yaml", epochs=50, imgsz=640, device="mps", patience=10, deterministic=False, workers=10, cache="ram", batch=128)