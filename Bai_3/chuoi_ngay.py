"""Nghiệp vụ thưởng chuỗi ngày mua hàng của khách thân thiết Bách Hóa Xanh.

Lịch sử là list các ngày mua (số nguyên: số thứ tự ngày, date.toordinal()),
tăng dần, không trùng. Một chuỗi gồm các ngày liên tiếp nhau. Mỗi ngày mua
được điểm bằng độ dài chuỗi tính đến ngày đó, tối đa 7 điểm.
"""

import timeit
from datetime import date

SAMPLE_DAYS = [
    date(2026, 11, day).toordinal() for day in (1, 2, 3, 5, 6, 10, 11, 12, 13)
]


def make_days():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_DAYS[:]


def make_big_days(n):
    """Có sẵn. Tạo lịch sử giả lập gồm n ngày mua."""
    start = date(2020, 1, 1).toordinal()
    return [start + index + index // 9 for index in range(n)]


def to_text(day):
    """Có sẵn. Chuyển số thứ tự ngày thành chuỗi YYYY-MM-DD."""
    return date.fromordinal(day).isoformat()


def _streak_end(days):
    """Đếm số ngày liên tiếp kết thúc tại phần tử cuối cùng."""
    if not days:
        return 0

    streak = 1
    index = len(days) - 1

    while index > 0 and days[index] == days[index - 1] + 1:
        streak += 1
        index -= 1

    return streak


def report_slow(days):
    """Có sẵn. Bản cũ đang chạy, KHÔNG sửa. Trả về (chuỗi dài nhất, chuỗi hiện tại kết thúc ở ngày cuối, tổng điểm);
    lịch sử rỗng trả (0, 0, 0)."""
    if not days:
        return 0, 0, 0
    longest, _, points = report_slow(days[:-1])
    current = _streak_end(days)
    return max(longest, current), current, points + min(current, 7)


def report_fast(days):
    """Tính báo cáo chuỗi trong một lượt duyệt, không làm thay đổi lịch sử."""
    longest = 0
    current = 0
    points = 0

    for index in range(len(days)):
        if index == 0 or days[index] != days[index - 1] + 1:
            current = 1
        else:
            current += 1

        if current > longest:
            longest = current

        points += min(current, 7)

    return longest, current, points


def add_day(days, text):
    """Kiểm tra và thêm ngày mua mới; lịch sử không đổi nếu dữ liệu không hợp lệ."""
    try:
        date_text = text.strip()
        purchase_date = date.fromisoformat(date_text)

        if len(date_text) != 10 or purchase_date.isoformat() != date_text:
            raise ValueError
    except (AttributeError, TypeError, ValueError):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")

    day_number = purchase_date.toordinal()

    if days and day_number <= days[-1]:
        latest_day = to_text(days[-1])
        raise ValueError(f"Ngày mua phải sau ngày mua gần nhất ({latest_day})")

    days.append(day_number)
    return day_number


def benchmark(sizes, number=3):
    """Đo thời gian trung bình mỗi lượt chạy của bản cũ và bản mới (ms)."""
    results = []

    for size in sizes:
        days = make_big_days(size)

        slow_seconds = timeit.timeit(lambda: report_slow(days), number=number)
        fast_seconds = timeit.timeit(lambda: report_fast(days), number=number)

        slow_ms = slow_seconds * 1000 / number
        fast_ms = fast_seconds * 1000 / number
        results.append((size, slow_ms, fast_ms))

    return results


def slow_fails(n):
    """Trả True nếu bản cũ gặp RecursionError với lịch sử n ngày."""
    days = make_big_days(n)

    try:
        report_slow(days)
    except RecursionError:
        return True

    return False
