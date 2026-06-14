from datetime import datetime
from .attendance_logic import attendance_book

def evaluate_flex_time():
    print("\n--- ĐÁNH GIÁ VI PHẠM ---")
    fmt = "%H:%M"
    start_limit = datetime.strptime("10:00", fmt)
    
    for emp in attendance_book:
        if emp['times'][1] is None:
            print(f"{emp['id']} - Chưa kết thúc ca.")
            continue
            
        time_in = datetime.strptime(emp['times'][0], fmt)
        time_out = datetime.strptime(emp['times'][1], fmt)
        
        # Kiểm tra muộn
        if time_in > start_limit:
            print(f"{emp['id']} - Vi phạm: Đến muộn quá 90 phút.")
        else:
            # Tính thời lượng làm việc
            duration = (time_out - time_in).total_seconds() / 3600
            if duration < 9:
                print(f"{emp['id']} - Vi phạm: Về sớm, chưa đủ 9 tiếng.")
            else:
                print(f"{emp['id']} - Hợp lệ: Hoàn thành ca làm việc.") 

                