import os
import random
import shutil

image_dir = r"C:\YOUR_LOCAL_PROJECT\MyApp\data_handle\dataset\images"
label_dir = r"C:\YOUR_LOCAL_PROJECT\MyApp\data_handle\dataset\labels"

USE_MOVE = True

images = [f for f in os.listdir(image_dir) if f.lower().endswith((".jpg", ".png"))]
random.shuffle(images)

split_index = int(0.8 * len(images))
train_images = images[:split_index]
val_images = images[split_index:]

for folder in [
    os.path.join(image_dir, "train"),
    os.path.join(image_dir, "val"),
    os.path.join(label_dir, "train"),
    os.path.join(label_dir, "val")
]:
    os.makedirs(folder, exist_ok=True)

def move_files(image_list, split):
    for img_name in image_list:
        img_path = os.path.join(image_dir, img_name)
        label_name = os.path.splitext(img_name)[0] + ".txt"
        label_path = os.path.join(label_dir, label_name)

        target_img = os.path.join(image_dir, split, img_name)
        target_label = os.path.join(label_dir, split, label_name)

        if os.path.exists(label_path):
            if USE_MOVE:
                shutil.move(img_path, target_img)
                shutil.move(label_path, target_label)
            else:
                shutil.copy(img_path, target_img)
                shutil.copy(label_path, target_label)
        else:
            print(f"⚠️ Không tìm thấy nhãn cho ảnh: {img_name}, bỏ qua...")

move_files(train_images, "train")
move_files(val_images, "val")

print("✅ Chia tập dữ liệu hoàn tất.")
print(f"🟢 Train: {len(train_images)} ảnh")
print(f"🟡 Val: {len(val_images)} ảnh")
