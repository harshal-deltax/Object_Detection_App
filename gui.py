from PyQt5.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox
)

from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtCore import QTimer, Qt

import cv2

from detector import ObjectDetector


class ObjectDetectionGUI(QWidget):

    def __init__(self):
        super().__init__()

        # =========================
        # Window Settings
        # =========================
        self.setWindowTitle("YOLO Object Detection")
        self.setGeometry(100, 100, 1200, 850)

        # =========================
        # Load YOLO Detector
        # =========================
        self.detector = ObjectDetector()

        # =========================
        # Webcam Variable
        # =========================
        self.cap = None

        # =========================
        # Company Logo
        # =========================
        self.logo_label = QLabel()

        logo_pixmap = QPixmap("deltax_og_image.png")

        self.logo_label.setPixmap(
            logo_pixmap.scaled(
                150,                 # Increased Logo Width
                150,                 # Increased Logo Height
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

        self.logo_label.setAlignment(Qt.AlignLeft)

        # =========================
        # Company Name
        # =========================
        self.company_name = QLabel(
            "DeltaX-AI India Pvt. Ltd."
        )

        self.company_name.setAlignment(
            Qt.AlignVCenter | Qt.AlignLeft
        )

        self.company_name.setStyleSheet(
            """
            font-size: 34px;
            font-weight: bold;
            padding-left: 20px;
            color: black;
            """
        )

        # =========================
        # Header Layout
        # Logo + Company Name Same Row
        # =========================
        header_layout = QHBoxLayout()

        header_layout.addWidget(
            self.logo_label,
            alignment=Qt.AlignLeft | Qt.AlignVCenter
        )

        header_layout.addWidget(
            self.company_name,
            alignment=Qt.AlignLeft | Qt.AlignVCenter
        )

        # Push Everything to Left Side
        header_layout.addStretch()

        # =========================
        # Video Display
        # =========================
        self.video_label = QLabel()

        self.video_label.setText("Camera Feed")

        self.video_label.setAlignment(Qt.AlignCenter)

        self.video_label.setStyleSheet(
            """
            border: 2px solid black;
            """
        )

        # =========================
        # Buttons
        # =========================
        self.start_button = QPushButton("Start")
        self.stop_button = QPushButton("Stop")
        self.exit_button = QPushButton("Exit")

        # Button Height
        self.start_button.setFixedHeight(50)
        self.stop_button.setFixedHeight(50)
        self.exit_button.setFixedHeight(50)

        # =========================
        # Button Layout
        # =========================
        button_layout = QVBoxLayout()

        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.stop_button)
        button_layout.addWidget(self.exit_button)

        # =========================
        # Main Layout
        # =========================
        main_layout = QVBoxLayout()

        # Add Header Layout
        main_layout.addLayout(header_layout)

        # Add Video Display
        main_layout.addWidget(self.video_label)

        # Add Buttons at Bottom
        main_layout.addLayout(button_layout)

        self.setLayout(main_layout)

        # =========================
        # Timer
        # =========================
        self.timer = QTimer()

        # Timer Connection
        self.timer.timeout.connect(self.update_frame)

        # =========================
        # Button Connections
        # =========================
        self.start_button.clicked.connect(
            self.start_detection
        )

        self.stop_button.clicked.connect(
            self.stop_detection
        )

        self.exit_button.clicked.connect(
            self.exit_application
        )

    def start_detection(self):
        """
        Start Webcam Detection
        """

        # Avoid Multiple Camera Open
        if self.cap is not None:
            return

        # Open Webcam
        self.cap = cv2.VideoCapture(0)

        if not self.cap.isOpened():

            QMessageBox.critical(
                self,
                "Error",
                "Unable to Open Webcam"
            )

            self.cap = None

            return

        # Start Timer
        self.timer.start(30)

    def update_frame(self):
        """
        Read Webcam Frame and Run YOLO Detection
        """

        # Check Camera
        if self.cap is None:
            return

        ret, frame = self.cap.read()

        if not ret:
            return

        # Detect Objects
        detected_frame = self.detector.detect_objects(frame)

        # Convert BGR → RGB
        rgb_image = cv2.cvtColor(
            detected_frame,
            cv2.COLOR_BGR2RGB
        )

        h, w, ch = rgb_image.shape

        bytes_per_line = ch * w

        qt_image = QImage(
            rgb_image.data,
            w,
            h,
            bytes_per_line,
            QImage.Format_RGB888
        )

        self.video_label.setPixmap(
            QPixmap.fromImage(qt_image)
        )

    def stop_detection(self):
        """
        Stop Webcam Detection
        """

        # Stop Timer
        self.timer.stop()

        # Release Camera
        if self.cap is not None:

            self.cap.release()

            self.cap = None

        # Clear Display
        self.video_label.clear()

        self.video_label.setText(
            "Detection Stopped"
        )

    def exit_application(self):
        """
        Exit Application
        """

        self.stop_detection()

        self.close()

    def closeEvent(self, event):
        """
        Handle Window Close Event
        """

        self.stop_detection()

        event.accept()