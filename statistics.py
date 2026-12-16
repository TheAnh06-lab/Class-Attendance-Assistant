
"""Thống kê chuyên cần."""
import attendance
import student

# Sinh viên vắng quá tỉ lệ này sẽ bị cảnh báo
MAX_ABSENT_RATE = 0.2


def report():
    students = student.get_all()
    records = attendance.get_all()
    if not students or not records:
        print("Chưa đủ dữ liệu để thống kê.")
        return
    print(f"{'MSSV':<12}{'Họ tên':<30}{'Có':>4}{'Muộn':>6}{'Phép':>6}{'Vắng':>6}{'Tỉ lệ':>8}")
    print("-" * 72)
    for s in students:
        count = {"c": 0, "m": 0, "p": 0, "v": 0}
        for marks in records.values():
            code = marks.get(s["mssv"])
            if code in count:
                count[code] += 1
        total = sum(count.values())
        if total == 0:
            print(f"{s['mssv']:<12}{s['name']:<30}  Chưa điểm danh")
            continue
        rate = (count["c"] + count["m"]) / total
        absent_rate = (count["p"] + count["v"]) / total
        warning = "  <-- Cảnh báo" if absent_rate > MAX_ABSENT_RATE else ""
        print(f"{s['mssv']:<12}{s['name']:<30}{count['c']:>4}{count['m']:>6}"
              f"{count['p']:>6}{count['v']:>6}{rate:>8.0%}{warning}")
