import cv2

from PyQt5.QtGui import QImage


def convert_bgr_to_rgb(frame):
    """
    Convert BGR Image to RGB
    """

    return cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )


def resize_frame(frame,
                 width=800,
                 height=600):
    """
    Resize Image Frame
    """

    return cv2.resize(
        frame,
        (width, height)
    )


def convert_to_qt_image(frame):
    """
    Convert OpenCV Frame to QImage
    """

    rgb_image = convert_bgr_to_rgb(frame)

    h, w, ch = rgb_image.shape

    bytes_per_line = ch * w

    qt_image = QImage(
        rgb_image.data,
        w,
        h,
        bytes_per_line,
        QImage.Format_RGB888
    )

    return qt_image