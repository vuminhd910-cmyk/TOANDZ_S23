from data.students import student_records
from utils import string_utils, random_utils
import reports.report_generator as report_gen

def main():
    while True:
        print("\n===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====")
        print("1. Xem danh sách sinh viên và điểm trung bình\n2. Chuẩn hóa tên sinh viên\n3. Sinh mã bài tập ngẫu nhiên\n4. Xuất báo cáo học tập\n5. Thoát chương trình")
        choice = input("Chọn chức năng (1-5): ")
        
        if choice == '1': report_gen.display_student_scores(student_records)
        elif choice == '2': 
            string_utils.normalize_student_names(student_records)
            print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")
        elif choice == '3': print(f"Mã bài tập: {random_utils.generate_assignment_code()}")
        elif choice == '4': report_gen.export_learning_report(student_records)
        elif choice == '5':
            print("Cảm ơn bạn đã sử dụng hệ thống!"); break
        else: print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.")

if __name__ == "__main__":
    main() 