"""Chương trình menu dòng lệnh thưởng chuỗi ngày mua Bách Hóa Xanh. Chạy: python main.py"""

from chuoi_ngay import (
    make_days,
    make_big_days,
    to_text,
    report_fast,
    add_day,
    benchmark,
    slow_fails,
)

SIZES = (200, 400, 800)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BÁCH HÓA XANH - THƯỞNG CHUỖI NGÀY MUA =====")
    print("1. Xem các ngày mua gần nhất")
    print("2. Ghi ngày mua")
    print("3. Báo cáo chuỗi và điểm thưởng")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Chạy menu và xử lý dữ liệu nhập từ bàn phím."""
    days = make_days()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        if choice == "1":
            try:
                raw_count = input("Số ngày cần xem: ").strip()
            except EOFError:
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                break

            try:
                count = int(raw_count)
                if count <= 0:
                    raise ValueError
            except ValueError:
                print("Lỗi: Số ngày phải là số nguyên dương")
                continue

            recent_days = days[-count:][::-1]
            if recent_days:
                print(", ".join(to_text(day) for day in recent_days))
            else:
                print("Chưa có ngày mua nào.")

        elif choice == "2":
            try:
                purchase_text = input("Ngày mua (YYYY-MM-DD): ")
                added_day = add_day(days, purchase_text)
                _, current_streak, _ = report_fast(days)
                print(
                    f"Đã ghi {to_text(added_day)}. "
                    f"Chuỗi hiện tại: {current_streak} ngày."
                )
            except EOFError:
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                break
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            longest, current, points = report_fast(days)
            print(
                f"Chuỗi dài nhất: {longest} ngày | "
                f"Chuỗi hiện tại: {current} ngày | Điểm thưởng: {points}"
            )

        elif choice == "4":
            print("n | bản cũ (ms) | bản mới (ms)")
            for size, slow_ms, fast_ms in benchmark(SIZES):
                print(f"{size} | {slow_ms:.2f} | {fast_ms:.3f}")

            if slow_fails(3000):
                print("Bản cũ với 3000 ngày: gặp RecursionError")
            else:
                print("Bản cũ với 3000 ngày: không gặp RecursionError")

        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
