from Tools import PolygonPower
import numpy as np
import os
import cv2

jack = PolygonPower()

def process_one_file(file_path, img_w, img_h):
    with open(file_path, 'r') as f:
        lines = f.readlines()

    polygons = []
    for line in lines:
        parts = line.strip().split()
        class_id = parts[0]
        coords = list(map(float, parts[1:]))
        # Denormalize
        polygon = [[coords[i]*img_w, coords[i+1]*img_h] for i in range(0, len(coords), 2)]
        polygons.append((class_id, polygon))

    found_pair = []
    no_hole_object = []
    used = [False]*len(polygons)

    for i, (class_id1, poly1) in enumerate(polygons):
        if used[i]:
            continue
        found = False
        for j, (class_id2, poly2) in enumerate(polygons):
            if j==i or used[j]:
                continue
            if class_id1 != class_id2:
                continue
            if jack.is_inside(poly1, poly2):
                found_pair.append((class_id1, poly1, poly2))
                used[i] = True
                used[j] = True
                found = True
                break
            elif jack.is_inside(poly2, poly1):
                found_pair.append((class_id1, poly2, poly1))
                used[i] = True
                used[j] = True
                found = True
                break
        if not found:
            no_hole_object.append((class_id1, poly1))
            used[i] = True

    results = []
    for class_id, parent, child in found_pair:
        merged = jack.merge_parent_child(np.array(parent), np.array(child))
        results.append((class_id, merged))

    for class_id, poly in no_hole_object:
        results.append((class_id, np.array(poly)))
    
    return results

input_dir = r'C:\YOUR_LOCAL_PROJECT\Polygon_with_holes\labels'
output_dir = r'C:\YOUR_LOCAL_PROJECT\Polygon_with_holes\labels2'
os.makedirs(output_dir, exist_ok=True)

# Lấy size từ 1 ảnh mẫu:
sample_img = cv2.imread(r'C:\YOUR_LOCAL_PROJECT\Polygon_with_holes\images\frame_0011_jpg.rf.2741f87bfffd0fbba046e0a0d08f63d0.jpg')
img_h, img_w = sample_img.shape[:2]

for filename in os.listdir(input_dir):
    if not filename.endswith('.txt'):
        continue
    file_path = os.path.join(input_dir, filename)
    merged_polygons = process_one_file(file_path, img_w, img_h)

    out_path = os.path.join(output_dir, filename)
    with open(out_path, 'w') as f:
        for class_id, polygon in merged_polygons:
            flat = polygon.reshape(-1)
            # Normalize ngược lại
            coords = ' '.join(str(v/img_w) if idx%2==0 else str(v/img_h) for idx,v in enumerate(flat))
            f.write(f"{class_id} {coords}\n")

    print(f"✅ Đã xử lý {filename}")
