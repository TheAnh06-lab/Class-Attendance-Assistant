
"""Quản lý buổi học."""
from datetime import datetime

import storage

FILE = "sessions.json"


def get_all():
    return storage.load(FILE, [])


def show():
    sessions = get_all()
    if not sessions:
        print("Chưa có buổi học nào.")
        return
    print(f"{'Mã':<6}{'Ngày':<14}{'Nội dung'}")
    print("-" * 45)
    for s in sessions:
        print(f"{s['id']:<6}{s['date']:<14}{s['topic']}")


def add():
    today = datetime.now().strftime("%d/%m/%Y")
    date = input(f"Ngày học dd/mm/yyyy (Enter = {today}): ").strip() or today
    try:
        date = datetime.strptime(date, "%d/%m/%Y").strftime("%d/%m/%Y")
    except ValueError:
        print("Ngày không hợp lệ.")
        return
    topic = input("Nội dung buổi học: ").strip()
    sessions = get_all()
    new_id = str(max((int(s["id"]) for s in sessions), default=0) + 1)
    sessions.append({"id": new_id, "date": date, "topic": topic})
    storage.save(FILE, sessions)
    print(f"Đã tạo buổi học mã {new_id}.")


def choose():
    """Hiện danh sách và cho người dùng chọn một buổi học."""
    sessions = get_all()
    show()
    if not sessions:
        return None
    sid = input("Nhập mã buổi học: ").strip()
    for s in sessions:
        if s["id"] == sid:
            return s
    print("Mã buổi học không tồn tại.")
    return None
