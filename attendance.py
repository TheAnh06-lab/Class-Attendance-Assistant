"""Điểm danh và xem kết quả điểm danh."""
import sessions
import storage
import student

FILE = "attendance.json"
# c = có mặt, m = đi muộn, p = vắng có phép, v = vắng không phép
STATUS = {"c": "Có mặt", "m": "Đi muộn", "p": "Vắng có phép", "v": "Vắng"}


def get_all():
    return storage.load(FILE, {})


def take():
    """Điểm danh lần lượt từng sinh viên. Làm lại buổi cũ để sửa."""
    students = student.get_all()
    if not students:
        print("Chưa có sinh viên.")
        return
    session = sessions.choose()
    if not session:
        return
    records = get_all()
    marks = records.get(session["id"], {})
    print("c = có mặt, m = muộn, p = có phép, v = vắng")
    print("Enter = giữ kết quả cũ (chưa có thì là có mặt), q = dừng")
    for s in students:
        old = marks.get(s["mssv"], "c")
        while True:
            key = input(f"{s['mssv']} - {s['name']} [{old}]: ").strip().lower() or old
            if key in STATUS or key == "q":
                break
            print("Chỉ nhập c, m, p, v hoặc q.")
        if key == "q":
            break
        marks[s["mssv"]] = key
    records[session["id"]] = marks
    storage.save(FILE, records)
    print("Đã lưu điểm danh.")


def view():
    session = sessions.choose()
    if not session:
        return
    marks = get_all().get(session["id"], {})
    print(f"\nBuổi {session['id']} - {session['date']} - {session['topic']}")
    for s in student.get_all():
        status = STATUS.get(marks.get(s["mssv"]), "Chưa điểm danh")
        print(f"{s['mssv']:<12}{s['name']:<30}{status}")


