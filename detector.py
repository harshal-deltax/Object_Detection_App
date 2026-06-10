# from ultralytics import YOLO
# import cv2


# class ObjectDetector:
#     def __init__(self, model_path="yolov8n.pt"):
#         """
#         Initialize YOLO Object Detector
#         """

#         print("[INFO] Loading YOLO Model...")

#         # Load YOLO Model
#         self.model = YOLO(model_path)

#         print("[INFO] YOLO Model Loaded Successfully")

#     def detect_objects(self, frame):
#         """
#         Perform Object Detection on Input Frame
#         """

#         # Run YOLO Inference
#         results = self.model(frame)

#         # Draw Bounding Boxes and Labels
#         annotated_frame = results[0].plot()

#         return annotated_frame

#     def detect_image(self, image_path):
#         """
#         Detect Objects from Image File
#         """

#         # Read Image
#         image = cv2.imread(image_path)

#         if image is None:
#             print("[ERROR] Unable to Load Image")
#             return None

#         # Detect Objects
#         detected_image = self.detect_objects(image)

#         return detected_image

#     def save_detected_image(self, input_image, output_image):
#         """
#         Save Detection Output Image
#         """

#         detected_image = self.detect_image(input_image)

#         if detected_image is not None:

#             cv2.imwrite(output_image, detected_image)

#             print(f"[INFO] Output Saved: {output_image}")

#     def process_video(self, video_path, output_path=None):
#         """
#         Perform Object Detection on Video File
#         """

#         cap = cv2.VideoCapture(video_path)

#         if not cap.isOpened():
#             print("[ERROR] Unable to Open Video")
#             return

#         # Get Video Information
#         width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
#         height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
#         fps = int(cap.get(cv2.CAP_PROP_FPS))

#         writer = None

#         # Save Output Video
#         if output_path is not None:

#             fourcc = cv2.VideoWriter_fourcc(*'mp4v')

#             writer = cv2.VideoWriter(
#                 output_path,
#                 fourcc,
#                 fps,
#                 (width, height)
#             )

#         print("[INFO] Processing Video...")

#         while True:

#             ret, frame = cap.read()

#             if not ret:
#                 break

#             # Run Detection
#             detected_frame = self.detect_objects(frame)

#             # Write Output
#             if writer is not None:
#                 writer.write(detected_frame)

#         cap.release()

#         if writer is not None:
#             writer.release()

#         print("[INFO] Video Processing Completed")

#     def webcam_detection(self):
#         """
#         Real-Time Webcam Object Detection
#         """

#         print("[INFO] Starting Webcam Detection...")

#         # Open Webcam
#         cap = cv2.VideoCapture(0)

#         if not cap.isOpened():
#             print("[ERROR] Unable to Access Webcam")
#             return

#         while True:

#             # Read Frame
#             ret, frame = cap.read()

#             if not ret:
#                 print("[ERROR] Failed to Read Frame")
#                 break

#             # Detect Objects
#             detected_frame = self.detect_objects(frame)

#             # Display Output
#             cv2.imshow("YOLO Object Detection", detected_frame)

#             # Press Q to Exit
#             key = cv2.waitKey(1)

#             if key == ord('q'):
#                 print("[INFO] Exiting Webcam Detection")
#                 break

#         # Release Resources
#         cap.release()

#         cv2.destroyAllWindows()

#     def get_model_classes(self):
#         """
#         Get YOLO Model Class Names
#         """

#         return self.model.names


# # Standalone Testing
# if __name__ == "__main__":

#     detector = ObjectDetector()

#     # Start Webcam Detection
#     detector.webcam_detection()

from ultralytics import YOLO


class ObjectDetector:

    def __init__(self):

        self.model = YOLO("yolov8n.pt")

    def detect_objects(self, frame):

        results = self.model(frame)

        annotated_frame = results[0].plot()

        return annotated_frame