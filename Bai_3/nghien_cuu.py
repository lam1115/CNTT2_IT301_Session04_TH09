"""Thử nghiệm đệ quy đuôi và đối chiếu với cách duyệt vòng lặp."""

import sys

from chuoi_ngay import make_big_days, report_fast


def current_streak_tail(days, index=0, current=0):
    """Tính chuỗi hiện tại bằng đệ quy đuôi, dùng current làm tham số tích lũy."""
    if index == len(days):
        return current

    if index == 0 or days[index] == days[index - 1] + 1:
        next_current = current + 1
    else:
        next_current = 1

    # Lời gọi đệ quy nằm cuối hàm, không còn phép tính nào sau lời gọi.
    return current_streak_tail(days, index + 1, next_current)


def main():
    days = make_big_days(5000)

    print("Giới hạn đệ quy hiện tại:", sys.getrecursionlimit())

    try:
        tail_result = current_streak_tail(days)
        print("Chuỗi hiện tại bằng đệ quy đuôi:", tail_result)
    except RecursionError:
        print("Đệ quy đuôi với 5.000 ngày: gặp RecursionError")

    longest, current, points = report_fast(days)
    print(
        "report_fast với 5.000 ngày: "
        f"(chuỗi dài nhất={longest}, chuỗi hiện tại={current}, điểm={points})"
    )


if __name__ == "__main__":
    main()
