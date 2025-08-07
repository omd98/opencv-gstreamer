from fastapi import FastAPI,Response
from fastapi.responses import StreamingResponse
import cv2
import numpy as np


app = FastAPI()

gst_pipeline = (
    "rtspsrc location=rtsp://admin:admin123456@192.168.89.3:554/Stream/Live/101?transportmode=unicast&profile=ONFProfileToken_101 ! "
    "decodebin ! "
    "videoconvert ! "
    "appsink sync=false"
)
cap = cv2.VideoCapture(gst_pipeline, cv2.CAP_GSTREAMER)
def gstreamer_pipeline():
    
    if not cap.isOpened():
        print("Error: Could not open video stream.")
        return None

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Could not read frame.")
                break
            _, buffer = cv2.imencode('.jpg', frame)

            yield (b'--frame\r\n'
                b'Content-Type: image/jpeg\r\n\r\n' + buffer.tobytes() + b'\r\n')

    finally:
        cap.release()

@app.get("/video")
async def video_feed():
    return StreamingResponse(gstreamer_pipeline(), media_type="multipart/x-mixed-replace; boundary=frame")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)