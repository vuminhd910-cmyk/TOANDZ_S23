attendance_book = [
    {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
    {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)},
    {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
]

def clock_in(m_id, name, time_in):
    # Kiểm tra trùng ID
    if any(emp['id'] == m_id for emp in attendance_book):
        return False
    attendance_book.append({"id": m_id, "name": name, "times": (time_in, None)})
    return True

def clock_out(m_id, time_out):
    for emp in attendance_book:
        if emp['id'] == m_id:
            # Ghi đè tuple mới (immutable)
            emp['times'] = (emp['times'][0], time_out)
            return True
    return False 