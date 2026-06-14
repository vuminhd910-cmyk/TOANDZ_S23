from tabulate import tabulate
from .attendance_logic import attendance_book

def display_records():
    table = []
    for emp in attendance_book:
        clock_out_val = emp['times'][1] if emp['times'][1] else "[Đang làm việc]"
        table.append([emp['id'], emp['name'], emp['times'][0], clock_out_val])
    
    print("\n--- BẢNG CHẤM CÔNG ---")
    print(tabulate(table, headers=["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"], tablefmt="grid")) 
    