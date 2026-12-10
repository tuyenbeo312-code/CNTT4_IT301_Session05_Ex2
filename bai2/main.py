"""Menu dòng lệnh cho hệ thống tiết kiệm tích lũy Techcombank."""

from tiet_kiem import (
    balance_after,
    money,
    months_to_reach,
    parse_money,
    parse_rate,
    yearly_table,
)


def show_menu():
    """In các chức năng chính của chương trình."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên trong giới hạn cho phép."""
    text = input(prompt).strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def show_years(balances, year=1):
    """In lần lượt số dư cuối mỗi năm bằng đệ quy."""
    if not balances:
        return
    print(f"Năm {year}: {money(balances[0])}")
    show_years(balances[1:], year + 1)


def main():
    """Chạy menu cho đến khi người dùng chọn thoát."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        try:
            choice = read_count(
                "Chọn chức năng (1-5): ",
                1,
                5,
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
            )

            if choice == 1:
                new_principal = parse_money(input("Tiền gửi (đồng): "))
                new_rate_bp = parse_rate(input("Lãi suất (%/năm): "))
                principal = new_principal
                rate_bp = new_rate_bp
                print(
                    f"Đã lưu: gửi {money(principal)}, "
                    f"lãi {rate_bp / 100:.2f}%/năm."
                )
            elif choice == 5:
                print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
                return
            elif principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            elif choice == 2:
                months = read_count(
                    "Số tháng (1-600): ",
                    1,
                    600,
                    "Số tháng phải là số nguyên từ 1 đến 600",
                )
                amount = balance_after(principal, rate_bp, months)
                print(f"Sau {months} tháng: {money(amount)}")
            elif choice == 3:
                target = parse_money(input("Mục tiêu (đồng): "))
                months = months_to_reach(principal, rate_bp, target)
                print(f"Cần {months} tháng để đạt {money(target)}.")
            elif choice == 4:
                years = read_count(
                    "Số năm (1-50): ",
                    1,
                    50,
                    "Số năm phải là số nguyên từ 1 đến 50",
                )
                show_years(yearly_table(principal, rate_bp, years))
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
