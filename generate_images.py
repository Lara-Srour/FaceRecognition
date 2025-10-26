import cv2   
from pathlib import Path 
import time

def saveImage(userid,username,usercounter,roi_img):
    Path(f"dataset/{userid}").mkdir(parents=True,exist_ok=True)#exist_ok=true to ensure that the function does not throw an error if the directory already exists
    cv2.imwrite(f"dataset/{userid}/{username}_{userid}_{usercounter}.jpg",roi_img)

cap = cv2.VideoCapture(0) #0 for default camera
face_cascade = cv2.CascadeClassifier("C:/Users/Admin/Desktop/AI_Project/Face_Recognition/haarcascade_frontalface_default.xml")


#####INPUT######
userid = 2
username = "Lara Srour"
################


usercounter = 0
capture_images = True


while True:
    ret,img = cap.read() #ret is a boolean value
     
    #??????????????
    if cap.get(cv2.CAP_PROP_POS_FRAMES) == cap.get(cv2.CAP_PROP_FRAME_COUNT): #CAP_PROP_POS_FRAMES returns the index of the current frame and CAP_PROP_FRAME_COUNT returns the total number of frames in the video capture.
        cap.set(cv2.CAP_PROP_POS_FRAMES,0) #sets the frame index back to 0 so that the video capture can start again from the beginning.

    if capture_images:
        faces = face_cascade.detectMultiScale(img,1.3,4)
        for (x,y,w,h) in faces:
            cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)
            roi = img[y:y+h,x:x+w] #region of interest
            saveImage(userid,username,usercounter,roi)
            usercounter +=1
            

    if usercounter >20:
        break

    cv2.imshow("FACE",img)
    k = cv2.waitKey(20)
    if k ==ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
