import math

def display_flights_logistics(flights):
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for i, f in enumerate(flights, 1):
        # Mỗi 10 khách cần 1 thùng nước, làm tròn lên
        water_barrels = math.ceil(f["passengers"] / 10)
        print(f"{i}. Mã: {f['flight_id']} | Khởi hành: {f['depart_time']} | Số khách: {f['passengers']:<3} | Dự phòng: {water_barrels} thùng nước.") 
        