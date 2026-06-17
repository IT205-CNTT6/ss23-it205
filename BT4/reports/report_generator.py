import datetime
from colorama import Fore, Style
from utils.score_utils import calculate_average, classify_student

def display_student_scores(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")

    for index, student in enumerate(records, start=1):
        average = calculate_average(student["scores"])
        rank = classify_student(average)

        print(
            f"{index}. [{student['student_id']}] {student['name']} | "
            f"Điểm: {student['scores']} | ĐTB: {average:.2f} - {rank}"
        )

def export_learning_report(records):
    total_students = len(records)
    passed = 0
    failed = 0

    for student in records:
        if calculate_average(student["scores"]) >= 5:
            passed += 1
        else:
            failed += 1

    with open("learning_report.txt", "w", encoding="utf-8") as f:
        f.write(f"Thời gian tạo: {datetime.datetime.now()}\n")
        f.write(f"Tổng SV: {total_students}\n")
        f.write(f"Đạt: {passed}\n")
        f.write(f"Cần cải thiện: {failed}\n")

    print(Fore.GREEN + ">> Đã xuất báo cáo ra file learning_report.txt" + Style.RESET_ALL)
