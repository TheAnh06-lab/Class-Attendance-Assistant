"""Tìm kiếm sinh viên và xem lịch sử điểm danh."""
import attendance
import sessions
import student


def search():
    key = input("Nhập MSSV, họ tên hoặc lớp: ").strip().lower()
    if not key:
        return
    found = [
        s for s in student.get_all()
        if key in s["mssv"].lower()
        or key in s["name"].lower()
        or key in s["class"].lower()
    ]
    student.show(found)
    # Nếu chỉ có một kết quả thì hiện thêm lịch sử điểm danh
    if len(found) == 1:
        records = attendance.get_all()
        print("\nLịch sử điểm danh:")
        for session in sessions.get_all():
            code = records.get(session["id"], {}).get(found[0]["mssv"])
            status = attendance.STATUS.get(code, "Chưa điểm danh")
            print(f"  {session['date']} (buổi {session['id']}): {status}")

