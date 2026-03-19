import cv2
import numpy as np
import dlib
from streamlit_webrtc  import webrtc_streamer
import streamlit as st
import av


# Callback function to process video frames
def video_frame_callback(frame):
    img = frame.to_ndarray(format="bgr24") # Convert video frame to NumPy array in BGR format
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) # Convert image to grayscale for face detection
    faces = face_cascade.detectMultiScale(gray, 1.3, 5) # Detect faces in the grayscale image
    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 5) # Draw rectangle around detected face
        roi_gray = gray[y:y + w, x:x + w] # Region of interest for eyes detection
        roi_color = img[y:y + h, x:x + w] # Region of interest in color image
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.3, 5) # Detect eyes within the face region
        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 5) # Draw rectangle around detected eyes    

    cv2.imshow('frame;, image')

    if cv2.waitKey(1). == ord('q'):
        break

st.release() 
cv2.destroyAllWindows()
    
        




    # Face detection and landmark prediction using dlib
    # detector = dlib.get_frontal_face_detector() 
    # predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")

    
    # faces = detector(gray)
    # for face in faces:
    #     landmarks = predictor(gray,face)
    #     x = landmarks.part(36).x
    #     y = landmarks.part(36).y

    #     cv2.circle(img, (x, y), 3, (0, 0, 255), 2)
    


    # Use detectMultiScale for face and eye detection ***



    
    return av.VideoFrame.from_ndarray(img, format="bgr24")





def main():
    # Set Streamlit page configuration
    st.set_page_config(page_title="iKeyboard", layout="centered")
    # Set the title and subtitle of the app
    st.title("iKeyboard")
    st.write("Type with your eyes using your camera!")

    st.write("Camera stream will appear below. Please allow access to your webcam.")

    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')


    webrtc_streamer(key="istreamer", video_frame_callback=video_frame_callback)



if __name__ == "__main__":
    main()









# print(cv2.videoio_registry.getCameraBackends())
# start=st.button("GET TYPING")

# try:
#     cap = cv2.VideoCapture(0, cv2.CAP_V4L2)
#     if not cap.isOpened():
#         raise RuntimeError("Camera device not accessible or not found")
# except Exception as e:
#     st.error(f"Cannot open camera: {str(e)}")
#     st.stop()

# st.write("Camera opened successfully. Displaying video stream...")

# # Use a streamlit empty container to update the video frame in place
# frame_placeholder = st.empty()

# try:
#     detector = dlib.get_frontal_face_detector()
#     predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")
# except Exception as e:
#     st.error(f"Cannot load face landmarks predictor: {str(e)}")
#     st.stop()

# while True:
#     _, frame = cap.read()
#     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

#     faces = detector(gray)
#     for face in faces:
#         # x, y = face.left(), faces.top() 
#         # x1, y1 = face.right(), face.bottom()

#         # cv2.rectangle(frame, (x, y), (x1, y1), (0,255, 0), 2)

#         landmarks = predictor(gray,face)
#         x = landmarks.part(36).x
#         y = landmarks.part(36).y

#         cv2.circle(frame, (x, y), 3, (0, 0, 255), 2)
        

#     cv2.imshow("Frame", frame)
# # if you press s, you will break the loop
#     key = cv2.waitKey(1)
    
#     if key == 27: 
#         break
# cap.release()
# cv2.destroyAllWindows()

# webrtc_streamer(key="streamer", sendback_audio=False)
