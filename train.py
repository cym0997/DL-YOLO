
from ultralytics import YOLO
import warnings
warnings.filterwarnings('ignore')

model = YOLO(r"/root/autodl-tmp/yolov11-main/ultralytics/cfg/models/11/yolo11s-NewConvBlock-WiOU-C3k2_DWR.yaml")
model.load("yolo11s.pt")

results = model.train(data=r"/root/autodl-tmp/yolov11-main/ExDark5/ExDark5.yaml", imgsz=640,epochs=200, batch=32, device=0, optimizer="SGD", workers=12,iou=0.5)
metrics=model.val()







