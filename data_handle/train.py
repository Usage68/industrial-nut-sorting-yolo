from ultralytics import YOLO
from multiprocessing import freeze_support

def main():
    model = YOLO("yolo11n.pt")  # load a pretrained model (recommended for training)

    # Train the model
    results = model.train(
        data=r"C:\YOUR_LOCAL_PROJECT\MyApp\coco8.yaml",
        epochs=200,
        device=0
    )

if __name__ == "__main__":
    freeze_support()  # Cần thiết khi dùng multiprocessing trên Windows
    main()
