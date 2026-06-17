import utils.random_utils as random_utils

from data.students import student_records
from reports.report_generator import display_student_scores, export_learning_report
from utils.string_utils import normalize_student_names

def show_menu():
    print("===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====")

def main():
    while True:
        show_menu()
        try:
            choice = int(input("Chọn chức năng (1-5): "))
        except ValueError:
            print("Chức năng không hợp lệ.")
            continue

        if choice == 1:
            display_student_scores(student_records)
        elif choice == 2:
            normalize_student_names(student_records)
        elif choice == 3:
            print(random_utils.generate_assignment_code())
        elif choice == 4:
            export_learning_report(student_records)
        elif choice == 5:
            break

if __name__ == "__main__":
    main()
