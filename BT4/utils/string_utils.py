def normalize_student_names(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- CHUẨN HÓA TÊN SINH VIÊN ---")

    for student in records:
        name = " ".join(student["name"].strip().split()).title()
        student["name"] = name
        print(student["student_id"] + ": " + student["name"])

    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")
