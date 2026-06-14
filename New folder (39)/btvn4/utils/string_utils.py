def normalize_student_names(records):
    for student in records:
        name = student["name"].strip()
        student["name"] = " ".join(name.split()).title() 