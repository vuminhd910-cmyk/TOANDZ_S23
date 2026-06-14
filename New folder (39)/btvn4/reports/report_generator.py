from utils.score_utils import calculate_average, classify_student
import datetime

def display_student_scores(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for i, s in enumerate(records, 1):
        avg = calculate_average(s["scores"])
        rank = classify_student(avg)
        print(f"{i}. [{s['student_id']}] {s['name']:<15} | Điểm: {s['scores']} | ĐTB: {avg:.2f} - {rank}")

def export_learning_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    # Third-party import
    from colorama import Fore, Style
    
    total = len(records)
    passed = sum(1 for s in records if calculate_average(s["scores"]) >= 5.0)
    failed = total - passed
    
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("learning_report.txt", "w", encoding="utf-8") as f:
        f.write(f"Báo cáo ngày: {timestamp}\nTổng số SV: {total}\nĐạt: {passed}\nCải thiện: {failed}")
    
    print(Fore.GREEN + f">> Đã xuất báo cáo ra file learning_report.txt" + Style.RESET_ALL) 
    