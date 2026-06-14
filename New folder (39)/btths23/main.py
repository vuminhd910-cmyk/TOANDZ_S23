from hrm_package import attendance_logic as logic
from hrm_package import ui_display as ui
from hrm_package.time_calc import evaluate_flex_time as evaluate

def main():
    while True:
        print("\n=== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===")
        print("1. Xem bảng chấm công\n2. Chấm công Vào\n3. Chấm công Ra\n4. Đánh giá vi phạm\n5. Thoát")
        choice = input("Chọn chức năng (1-5): ")

        if choice == '1': ui.display_records()
        elif choice == '2':
            m_id = input("Mã NV: "); name = input("Tên: "); t_in = input("Giờ vào (HH:MM): ")
            if logic.clock_in(m_id, name, t_in): print("Thành công!")
            else: print("Lỗi: Mã NV đã tồn tại.")
        elif choice == '3':
            m_id = input("Mã NV: "); t_out = input("Giờ ra (HH:MM): ")
            if logic.clock_out(m_id, t_out): print("Đã cập nhật!")
        elif choice == '4': evaluate()
        elif choice == '5': break
        else: print("Chức năng không hợp lệ.")

if __name__ == "__main__":
    main() 