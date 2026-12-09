import cv2
import numpy as np
import os

images_dir = r'C:\YOUR_LOCAL_PROJECT\Polygon_with_holes\images'
labels_dir = r'C:\YOUR_LOCAL_PROJECT\Polygon_with_holes\labels2'

image_extensions = ['.jpg', '.jpeg', '.png', '.bmp']

count = 0  # Số ảnh đã hiển thị

for filename in os.listdir(images_dir):
    name, ext = os.path.splitext(filename)
    if ext.lower() in image_extensions:
        image_path = os.path.join(images_dir, filename)
        txt_filename = name + '.txt'
        label_path = os.path.join(labels_dir, txt_filename)

        if not os.path.exists(label_path):
            print(f"⚠️ Không tìm thấy label cho {filename}")
            continue

        image = cv2.imread(image_path)
        h, w = image.shape[:2]

        with open(label_path, 'r') as f:
            lines = f.readlines()
            contours = []
            for line in lines:
                parts = line.strip().split()
                coords = list(map(float, parts[1:]))
                polygon = np.array([[coords[i]*w, coords[i+1]*h] for i in range(0, len(coords), 2)])
                contour = polygon.reshape(-1, 1, 2).astype(np.int32)
                contours.append(contour)

        # In diện tích từng polygon
        print(f'Ảnh: {filename}')
        for i, contour in enumerate(contours):
            perimeter = cv2.arcLength(contour, closed=True)
            area = cv2.contourArea(contour)
            print(f'  Polygon {i+1}:\nperimeter: {perimeter:.2f}\narea: {area:.2f} pixels')

        if len(contours) > 0:
            mask = np.zeros_like(image)
            mask2 = mask.copy()
            cv2.fillPoly(mask, contours, (255,255,255))
            cv2.fillPoly(mask2, contours, (50, 200, 200))  
            result = cv2.addWeighted(image, 0.7, mask2, 0.3, 0)
            cv2.drawContours(result, contours, -1, (0,0,255), 2)

        cv2.imshow('Polygon Viewer', result)
        #cv2.imshow('mask', mask)
        cv2.waitKey(4000)  # delay 4 giây

        count += 1
        print(f'>>> Đã hiển thị {count} ảnh\n')

cv2.destroyAllWindows()
