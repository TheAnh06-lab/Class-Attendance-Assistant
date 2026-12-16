"""Chương trình điểm danh, quản lý sinh viên."""
import attendance
import search
import sessions
import statistics
import student

MENU = """
===== ĐIỂM DANH SINH VIÊN =====
1. Xem danh sách sinh viên
2. Thêm sinh viên
3. Sửa sinh viên
4. Xóa sinh viên
5. Tạo buổi học
6. Xem danh sách buổi học
7. Điểm danh
8. Xem điểm danh theo buổi
9. Tìm kiếm sinh viên
10. Thống kê chuyên cần
0. Thoát"""

ACTIONS = {
    "1": lambda: student.show(student.get_all()),
    "2": student.add,
    "3": student.edit,
    "4": student.delete,
    "5": sessions.add,
    "6": sessions.show,
    "7": attendance.take,
    "8": attendance.view,
    "9": search.search,
    "10": statistics.report,
}


def main():
    while True:
        print(MENU)
        choice = input("Chọn chức năng: ").strip()
        if choice == "0":
            print("Tạm biệt!")
            break
        action = ACTIONS.get(choice)
        if action:
            action()
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()

