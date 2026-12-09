import os
import shutil

def rename_and_move_images(source_folder, destination_folder, prefix="image_", start_index=1):
    """
    Đổi tên tất cả các tệp ảnh trong một thư mục nguồn và di chuyển chúng sang thư mục đích,
    với hậu tố tăng dần có thể kiểm soát chỉ số bắt đầu.

    Args:
        source_folder (str): Đường dẫn đến thư mục chứa ảnh gốc.
        destination_folder (str): Đường dẫn đến thư mục sẽ lưu ảnh đã đổi tên.
        prefix (str, optional): Tiền tố cho tên ảnh mới. Mặc định là "image_".
        start_index (int, optional): Chỉ số bắt đầu cho hậu tố số. Mặc định là 1.
    """

    if not os.path.exists(source_folder):
        print(f"Lỗi: Thư mục nguồn '{source_folder}' không tồn tại.")
        return

    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)
        print(f"Đã tạo thư mục đích '{destination_folder}'.")

    image_extensions = ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp')
    
    current_index = start_index
    processed_count = 0

    for filename in os.listdir(source_folder):
        if os.path.isfile(os.path.join(source_folder, filename)) and filename.lower().endswith(image_extensions):
            file_extension = os.path.splitext(filename)[1]
            new_filename = f"{prefix}{current_index}{file_extension}"
            
            source_path = os.path.join(source_folder, filename)
            destination_path = os.path.join(destination_folder, new_filename)
            
            try:
                shutil.move(source_path, destination_path)
                print(f"Đã đổi tên và di chuyển: '{filename}' -> '{new_filename}'")
                current_index += 1 
                processed_count += 1
            except Exception as e:
                print(f"Lỗi khi xử lý tệp '{filename}': {e}")

    print(f"\nQuá trình hoàn tất. Đã xử lý {processed_count} ảnh.")
    print(f"Chỉ số cuối cùng được sử dụng: {current_index - 1 if processed_count > 0 else start_index -1 }")



if __name__ == "__main__":
   
    source_folder_path = r"C:\YOUR_LOCAL_PROJECT\PyVenv\data_handle\frame_raw_obtain" 
    destination_folder_path = r"C:\YOUR_LOCAL_PROJECT\PyVenv\data_handle\M10" 

    rename_and_move_images(source_folder_path, destination_folder_path, prefix="image_", start_index=271)

    print("\n" + "="*50 + "\n")
