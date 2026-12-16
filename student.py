
"""Quản lý sinh viên: thêm, sửa, xóa, xem danh sách."""
import storage

FILE = "students.json"
ATTENDANCE_FILE = "attendance.json"


def get_all():
    return storage.load(FILE, [])


def find(mssv):
    for s in get_all():
        if s["mssv"].lower() == mssv.lower():
            return s
    return None


def show(students):
    if not students:
        print("Không có sinh viên nào.")
        return
    print(f"{'MSSV':<12}{'Họ tên':<30}{'Lớp':<10}")
    print("-" * 52)
    for s in students:
        print(f"{s['mssv']:<12}{s['name']:<30}{s['class']:<10}")


def add():
    mssv = input("MSSV: ").strip()
    name = input("Họ tên: ").strip()
    lop = input("Lớp: ").strip()
    if not mssv or not name:
        print("MSSV và họ tên không được để trống.")
        return
    if find(mssv):
        print("MSSV đã tồn tại.")
        return
    students = get_all()
    students.append({"mssv": mssv, "name": name, "class": lop})
    storage.save(FILE, students)
    print("Đã thêm sinh viên.")


def edit():
    mssv = input("MSSV cần sửa: ").strip()
    students = get_all()
    for s in students:
        if s["mssv"].lower() == mssv.lower():
            s["name"] = input(f"Họ tên mới ({s['name']}): ").strip() or s["name"]
            s["class"] = input(f"Lớp mới ({s['class']}): ").strip() or s["class"]
            storage.save(FILE, students)
            print("Đã cập nhật.")
            return
    print("Không tìm thấy sinh viên.")


def delete():
    student = find(input("MSSV cần xóa: ").strip())
    if not student:
        print("Không tìm thấy sinh viên.")
        return
    if input(f"Xóa {student['name']}? (c/k): ").strip().lower() != "c":
        return
    mssv = student["mssv"]
    storage.save(FILE, [s for s in get_all() if s["mssv"] != mssv])
    # Xóa luôn dữ liệu điểm danh của sinh viên này
    records = storage.load(ATTENDANCE_FILE, {})
    for marks in records.values():
        marks.pop(mssv, None)
    storage.save(ATTENDANCE_FILE, records)
    print("Đã xóa.")
