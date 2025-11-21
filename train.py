# Ultralytics 🚀 AGPL-3.0 License - https://ultralytics.com/license

from ultralytics import YOLO

if __name__ == "__main__":
    # 加载预训练模型
    model = YOLO("yolov8s.pt")

    # 开始训练
    model.train(
        data="data.yaml",
        epochs=500,
        imgsz=640,
        batch=16,
    )
