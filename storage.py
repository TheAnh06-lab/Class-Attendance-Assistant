
"""Đọc và ghi dữ liệu JSON trong thư mục data."""
import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def load(filename, default):
    """Đọc file. Nếu chưa có hoặc file rỗng thì trả về giá trị mặc định."""
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8-sig") as f:
        text = f.read().strip()
    if not text:
        return default
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        # Dừng lại để không ghi đè làm mất dữ liệu cũ
        raise SystemExit(f"Lỗi: file data/{filename} sai định dạng JSON.")
    if not data:
        return default
    if type(data) is not type(default):
        raise SystemExit(f"Lỗi: file data/{filename} không đúng cấu trúc.")
    return data


def save(filename, data):
    os.makedirs(DATA_DIR, exist_ok=True)
    path = os.path.join(DATA_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
