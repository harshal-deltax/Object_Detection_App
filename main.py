# import sys
# import cv2
# from PyQt5.QtWidgets import (
#     QApplication,
#     QLabel,
#     QPushButton,
#     QVBoxLayout,
#     QWidget,
#     QMessageBox,
# )
# from PyQt5.QtGui import QImage, QPixmap
# from PyQt5.QtCore import QTimer

# from ultralytics import YOLO


# class ObjectDetectionApp(QWidget):
#     def __init__(self):
#         super().__init__()

#         self.setWindowTitle("YOLO Object Detection")
#         self.setGeometry(100, 100, 900, 700)

#         # Load YOLO Model
#         self.model = YOLO("yolov8n.pt")

#         # Webcam
#         self.cap = None

#         # GUI Components
#         self.video_label = QLabel(self)
#         self.video_label.resize(800, 600)

#         self.start_button = QPushButton("Start Detection")
#         self.stop_button = QPushButton("Stop Detection")
#         self.exit_button = QPushButton("Exit")

#         # Layout
#         layout = QVBoxLayout()
#         layout.addWidget(self.video_label)
#         layout.addWidget(self.start_button)
#         layout.addWidget(self.stop_button)
#         layout.addWidget(self.exit_button)

#         self.setLayout(layout)

#         # Button Actions
#         self.start_button.clicked.connect(self.start_detection)
#         self.stop_button.clicked.connect(self.stop_detection)
#         self.exit_button.clicked.connect(self.close_application)

#         # Timer for frame updates
#         self.timer = QTimer()
#         self.timer.timeout.connect(self.update_frame)

#     def start_detection(self):
#         self.cap = cv2.VideoCapture(0)

#         if not self.cap.isOpened():
#             QMessageBox.critical(self, "Error", "Unable to access webcam")
#             return

#         self.timer.start(30)

#     def update_frame(self):
#         ret, frame = self.cap.read()

#         if not ret:
#             return

#         # YOLO Detection
#         results = self.model(frame)

#         # Draw detections
#         annotated_frame = results[0].plot()

#         # Convert BGR to RGB
#         rgb_image = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)

#         h, w, ch = rgb_image.shape
#         bytes_per_line = ch * w

#         qt_image = QImage(
#             rgb_image.data,
#             w,
#             h,
#             bytes_per_line,
#             QImage.Format_RGB888,
#         )

#         self.video_label.setPixmap(QPixmap.fromImage(qt_image))

#     def stop_detection(self):
#         self.timer.stop()

#         if self.cap is not None:
#             self.cap.release()

#         self.video_label.clear()

#     def close_application(self):
#         self.stop_detection()
#         self.close()

#     def closeEvent(self, event):
#         self.stop_detection()
#         event.accept()


# if __name__ == "__main__":
#     app = QApplication(sys.argv)

#     window = ObjectDetectionApp()
#     window.show()

#     sys.exit(app.exec_())

import sys
from PyQt5.QtWidgets import QApplication
from gui import ObjectDetectionGUI

app = QApplication(sys.argv)

window = ObjectDetectionGUI()
window.show()

sys.exit(app.exec_())