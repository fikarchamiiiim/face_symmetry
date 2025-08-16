from PyQt5 import QtGui
from PyQt5.QtCore import QThread, Qt, pyqtSignal
from PyQt5.QtGui import QImage
import cv2

class CameraStream(QThread):
    """A QThread for streaming video from a camera.

    This thread continuously reads frames from a video source, converts
    them to a QImage, and emits a signal to update the UI.

    Attributes
    ----------
    changePixmap : pyqtSignal
        A signal that emits a QImage for each new frame.
    """
    changePixmap = pyqtSignal(QImage)

    def setCamera(self, url):
        """Sets the camera source URL or device index.

        Parameters
        ----------
        url : str or int
            The URL of the video stream or the device index of the camera.
        """
        self.number_of_cam = url
    
    def set_name_of_camera(self, cam_name):
        """Sets a name for the camera, used for saving captured images.

        Parameters
        ----------
        cam_name : str
            A name to identify the camera (e.g., 'front' or 'side').
        """
        self.name_of_cam = cam_name

    def run(self):
        """Starts the camera stream.

        This method is the entry point for the thread. It opens the video
        source and enters a loop to read frames, convert them, and emit
        the `changePixmap` signal.
        """
        # Stream From Camera
        # ==================================================================
        self.cap = cv2.VideoCapture(self.number_of_cam)
        while True:
            self.ret, self.frame = self.cap.read()
            if self.ret:
                # https://stackoverflow.com/a/55468544/6622587
                self.rgbImage = cv2.cvtColor(self.frame, cv2.COLOR_BGR2RGB)
                h, w, ch = self.rgbImage.shape
                bytesPerLine = ch * w
                convertToQtFormat = QImage(self.rgbImage.data, w, h, bytesPerLine, QImage.Format_RGB888)
                p = convertToQtFormat.scaled(580, 657, Qt.KeepAspectRatio)
                self.changePixmap.emit(p)

        # (Developing) Stream From Image
        # ==================================================================
        # self.imgCv = cv2.imread(self.number_of_cam)
        # self.imgCv = cv2.resize(self.imgCv, (420,335))
        # self.imgRGB = cv2.cvtColor(self.imgCv, cv2.COLOR_BGR2RGB)
        # qimg = QtGui.QImage(self.imgRGB.data, self.imgRGB.shape[1],self.imgRGB.shape[0], QtGui.QImage.Format_RGB888)
        # p = qimg.scaled(580, 657)
        # self.changePixmap.emit(p)

    def capture(self):
        """Captures the current frame and saves it to a file."""
        cv2.imwrite(f"temp_images\capture_cam_{self.name_of_cam}.png", self.frame)
        # cv2.imwrite(f"temp_images\capture_cam_{self.name_of_cam}.png", self.imgCv)
        print(f"oke cam {self.name_of_cam}")

class CameraCapture(QThread):
    """A QThread for loading and displaying a captured image.

    This thread loads an image from a file, converts it to a QImage,
    and emits a signal to display it in the UI.

    Attributes
    ----------
    changePixmap : pyqtSignal
        A signal that emits the loaded QImage.
    """
    changePixmap = pyqtSignal(QImage)

    def set_image(self, image):
        """Sets the file path of the image to be loaded.

        Parameters
        ----------
        image : str
            The file path of the image.
        """
        self.image_capture = image

    def run(self):
        """Loads the image and emits it.

        This is the entry point for the thread. It reads the image file,
        resizes and converts it, and then emits the `changePixmap` signal.
        """
        imgCv = cv2.imread(self.image_capture)
        imgCv = cv2.resize(imgCv, (420,335))
        self.imgRGB = cv2.cvtColor(imgCv, cv2.COLOR_BGR2RGB)
        qimg = QtGui.QImage(self.imgRGB.data, self.imgRGB.shape[1],self.imgRGB.shape[0], QtGui.QImage.Format_RGB888)
        p = qimg.scaled(580, 657, Qt.KeepAspectRatio)
        self.changePixmap.emit(p)
    
    def drawing_cam(self,num_cam, x, y):
        """Draws on the camera image (not fully implemented).

        This method appears to be for drawing on the image, but its
        implementation is incomplete.

        Parameters
        ----------
        num_cam : int
            The camera number (unused).
        x : int
            The x-coordinate for drawing (unused).
        y : int
            The y-coordinate for drawing (unused).
        """
        global coordinate_1, coordinate_2

        p = QtGui.QImage(self.imgRGB.data, self.imgRGB.shape[1],self.imgRGB.shape[0], QtGui.QImage.Format_RGB888)
        self.changePixmap.emit(p)