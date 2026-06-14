from core.logistics import display_flights_logistics
from core.manager import check_duplicate_id
from utils.time_helper import calculate_eta
from utils.file_helper import create_log_directory
from datetime import datetime

# Dữ liệu khởi tạo
flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]

def main():
    while True:
        print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("==================================================")
        
        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
            
            match choice:
                case 1:
                    display_flights_logistics(flights)
                
                case 2:
                    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
                    fid = input("Nhập mã chuyến bay: ").strip().upper()
                    if check_duplicate_id(fid, flights):
                        print(">> Lỗi: Mã chuyến bay đã tồn tại!")
                        continue
                        
                    try:
                        pax = int(input("Nhập số lượng hành khách: "))
                        time_str = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
                        # Kiểm tra định dạng thời gian
                        datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S")
                        duration = int(input("Nhập số phút bay: "))
                        
                        flights.append({
                            "flight_id": fid, 
                            "passengers": pax, 
                            "depart_time": time_str, 
                            "duration_min": duration
                        })
                        print(f">> Thêm chuyến bay {fid} thành công!")
                    except ValueError:
                        print(">> Lỗi: Sai định dạng thời gian hoặc số lượng khách không hợp lệ!")
                
                case 3:
                    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
                    fid = input("Nhập mã chuyến bay cần tính: ").upper()
                    flight = next((f for f in flights if f["flight_id"] == fid), None)
                    
                    if flight:
                        eta = calculate_eta(flight["depart_time"], flight["duration_min"])
                        print(f"-> Chuyến bay {fid} cất cánh lúc: {flight['depart_time']}")
                        print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta}")
                    else:
                        print(">> Không tìm thấy chuyến bay.")
                
                case 4:
                    print("\n----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
                    create_log_directory("aviation_logs")
                
                case 5:
                    print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                    break
                
                case _:
                    print(">> Lựa chọn không hợp lệ, vui lòng chọn từ 1-5.")
                    
        except ValueError:
            print(">> Lỗi: Vui lòng nhập một con số từ 1-5!")

if __name__ == "__main__":
    main() 