import cv2

rtsp_url_big_camera = "rtsp://admin:admin123456@192.168.89.3:554/Stream/Live/101?transportmode=unicast&profile=ONFProfileToken_101"

rtsp_url_small_ptz = "rtsp://admin:admin@192.168.89.2:554/11"
rtsp_url_small_cam = "rtsp://192.168.89.5:554/stream1"


cap = cv2.VideoCapture(rtsp_url_small_ptz)

if not cap.isOpened():
    print("Error: Could not open video stream.")
    exit()

while True:
    ret, frame = cap.read()
    
    if not ret:
        print("Error: Could not read frame.")
        break
    
    cv2.imshow('RTSP Small Camera Stream', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()