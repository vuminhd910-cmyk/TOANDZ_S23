import os

def create_log_directory(dir_name="aviation_logs"):
    if os.path.exists(dir_name):
        print(f"[SYSTEM] Thư mục '{dir_name}' đã tồn tại, bỏ qua bước khởi tạo.")
    else:
        os.mkdir(dir_name)
        print(f"[SYSTEM] Thư mục '{dir_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
        print("[SYSTEM] Tạo thư mục thành công!") 