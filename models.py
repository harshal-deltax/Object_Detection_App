from ultralytics import YOLO


class YOLOModel:

    def __init__(self,
                 model_path="yolov8n.pt"):
        """
        Load YOLO Model
        """

        self.model = YOLO(model_path)

    def predict(self, frame):
        """
        Run YOLO Prediction
        """

        results = self.model(frame)

        return results