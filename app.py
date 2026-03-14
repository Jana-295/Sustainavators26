from streamlit_webrtc import webrtc_streamer
import av
import cv2

cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

class VideoProcessor:
        def recv(self, frame):
            frm = frame.to_ndarray(format="bgr24")
              
            
            return av.VideoFrame.from_ndarray(frm, format='bgr24')

webrtc_streamer(key="key", video_processor_factory=VideoProcessor)