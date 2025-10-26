import os
import cv2
import numpy as np
from PIL import Image
import pickle



#####INPUT######
Pickle_file = "Test"
################

path=f"dataset"
lbph_recognizer = cv2.face.LBPHFaceRecognizer_create()

def getimagewithid(path):
    current_id = 0
    label_ids = {} #store the mapping between the person's name and their ID,
    faces=[]
    ids=[]
    for folderData in os.listdir(path):
        folder_path = f"dataset/{folderData}"
        for imagepath in os.listdir(folder_path):
            facesim = Image.open(f"{folder_path}/{imagepath}").convert("L") #argument "L" indicating that it should be converted to grayscale
            imgnp = np.array(facesim, "uint8") 
            id = int(imagepath.split(".")[0].split("_")[1])
            name =str(imagepath.split(".")[0].split("_")[0])
            if not name in label_ids:
                label_ids[name] = current_id
                current_id+=1    
            id = label_ids[name] 
            faces.append(imgnp)
            ids.append(id)
            cv2.waitKey(10) #10ms

    return np.array(ids),faces,label_ids
    
       
ids,faces,label_ids = getimagewithid(path)

# Create the "Yaml" directory if it does not exist
os.makedirs("Yaml", exist_ok=True)
with open(f"Yaml/{Pickle_file}.pickle", 'wb' ) as f: #'wb': write binary mode
    pickle.dump(label_ids,f)



lbph_recognizer.train(faces,ids)
lbph_recognizer.save(f"Yaml/{Pickle_file}.yml")


#each time we enter a new dataset we should make train for all faces 