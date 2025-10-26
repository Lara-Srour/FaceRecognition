import cv2
from PySide6 import QtCore
from PySide6.QtCore import Slot
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_GUI import Ui_MainWindow
import time
import pickle
#alert window 
from ui_alertwindow import Ui_MainWindow as AlertWindowUI

#import csv
#import datetime


face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
cap = cv2.VideoCapture(0)


lbph_recognizer = cv2.face.LBPHFaceRecognizer_create() #Local Binary Patterns Histograms (LBPH) algorithm
lbph_recognizer.read("Yaml/Test.yml")
labels = {"person_name": 1}
with open("Yaml/Test.pickle", 'rb') as f:
    og_labels = pickle.load(f)
    labels = {v: k for k, v in og_labels.items()}

class AlertWindow(QMainWindow, AlertWindowUI):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        #Remove window title bar
        self.setWindowFlags(QtCore.Qt.FramelessWindowHint)
        #set main window background transparent
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)

        self.btn_close.clicked.connect(self.close_alert_window)  # Connect the close button to the slot

    @Slot()
    def show_alert_window(self, name):
        self.lbl_name.setText(name)
        self.show()

    @Slot()
    def close_alert_window(self):
        self.close()

    @Slot()
    def hide_alert_window(self):
        self.hide()
       
    
        

class FaceRecognition(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        
        # Create an instance of the AlertWindow class
        self.alert_window = AlertWindow()

        #Remove window title bar
        self.setWindowFlags(QtCore.Qt.FramelessWindowHint)
        #set main window background transparent
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)

        #buttons 
        self.start.clicked.connect(self.start_clicked)
        self.stop.clicked.connect(self.stop_clicked)
        self.logout.clicked.connect(self.logout_clicked)
        self.alert_window.btn_close.clicked.connect(self.alert_window.close_alert_window)

    

        
    @Slot()
    def logout_clicked(self):
        self.close()


    @Slot()
    def start_clicked(self):
     
     face_last_seen = {}  # Dictionary to track the last time a face was seen
     face_detected = False  # Flag to track if a face has been detected
     #ptime =0
     self.start.setEnabled(False)  # Disable the start button
    
     while True:
        ret, img = cap.read()
        img = cv2.flip(img, 1)  # Flip the frame horizontally
        
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 4)
        Match = 70
        for (x, y, w, h) in faces:
            id, conf = lbph_recognizer.predict(gray[y:y+h, x:x+w])
            if conf < (1 - Match/100) * 255:
                cv2.rectangle(img, (x, y), (x+w, y+h), (0,0, 255), 2)
                name =labels[id] 
                current_time = time.time()
                #per = (1-conf/255)*100 
                #cv2.putText(img,f"{name} {int(per)}%",(x,y),cv2.FONT_HERSHEY_COMPLEX,1,(0,0,255),2)  
                #here the alert window should pop
                # Show the alert window for known faces
                face_detected = True 
                #data = [name, current_time]

                if name not in face_last_seen or current_time - face_last_seen[name] > 60.0:
                        self.alert_window.show_alert_window(name)
                         # Open the CSV file in append mode
                        #with open('face_data.csv', 'a', newline='') as file:
                            #writer = csv.writer(file)
                            #writer.writerow(data)
                        face_last_seen[name] = current_time
                        
            else:
                 
                 cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)  
                 #self.alert_window.hide_alert_window() 
                 face_detected = False
               
                    
                #cv2.putText(img,"Unknown",(x,y),cv2.FONT_HERSHEY_COMPLEX,1,(0,255,0),1,cv2.LINE_AA)

                
        
        #ctime = time.time()
        #fps = 1 / (ctime - ptime)
        #ptime = ctime
        #cv2.putText(img, f"{int(fps)}", (20, 30), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 1, cv2.LINE_AA)
        
        # Convert the OpenCV image to QImage
        height, width, channel = img.shape
        bytesPerLine = 3 * width
        qImg = QImage(img.data, width, height, bytesPerLine, QImage.Format_RGB888).rgbSwapped()
        
        # Clear the current image in the webcam label
        self.webcam.clear()
        
        # Set the webcam video as the border image of the webcam label
        self.webcam.setStyleSheet("border-radius: 7px; background-color: transparent;border-width: 0px; ")
        self.webcam.setPixmap(QPixmap.fromImage(qImg))
        
        # Process GUI events to keep the UI responsive
        QApplication.processEvents()
        

    @Slot()
    def stop_clicked(self):
      cap.release()  # Release the video capture
      cv2.destroyAllWindows()
     
      self.webcam.setStyleSheet("border: none;")  # Clear the existing stylesheet
      self.webcam.setPixmap(QPixmap(":/newPrefix/GUI/webcam.jpeg"))  # Set the default image as pixmap
      self.start.setEnabled(True)  # Enable the start button



app = QApplication([])
window = FaceRecognition()
window.show()
app.exec()
