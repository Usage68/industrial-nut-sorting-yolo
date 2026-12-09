import cv2
import os

video_path = r'C:\YOUR_LOCAL_PROJECT\MyApp\Video Test\a.avi'
save_dir = r'C:\YOUR_LOCAL_PROJECT\MyApp\data_handle\frame_raw_obtain'
os.makedirs(save_dir, exist_ok=True)

cap = cv2.VideoCapture(video_path)
frame_interval = 10  

i = 0
frame_id = 0
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    if i % frame_interval == 0:
        filename = os.path.join(save_dir, f"frame_{frame_id:04d}.jpg")
        cv2.imwrite(filename, frame)
        frame_id += 1
    i += 1

cap.release()
print(f"Đã trích {frame_id} ảnh")