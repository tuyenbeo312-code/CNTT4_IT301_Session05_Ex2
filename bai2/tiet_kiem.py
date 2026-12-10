"""Nghiệp vụ tính tiết kiệm tích lũy với lãi nhập gốc hằng tháng."""

MAX_MONTHS = 600


def money(amount):
    """Định dạng số tiền nguyên theo cách viết quen thuộc ở Việt Nam."""
    return f"{amount:,}".replace(",", ".") + "đ"


def parse_money(text):
    """Đọc số tiền nguyên từ 1.000.000 đến 10.000.000.000 đồng."""
    message = "Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000"
    text = text.strip()
    if not text.isdigit() or not 1_000_000 <= int(text) <= 10_000_000_000:
        raise ValueError(message)
    return int(text)


def parse_rate(text):
    """Đọc lãi suất từ 0 đến 20%/năm, đổi sang điểm cơ bản."""
    message = "Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân"
    text = text.strip().replace(",", ".")
    whole, _, fraction = text.partition(".")
    if not whole.isdigit() or len(fraction) > 2:
        raise ValueError(message)
    if fraction and not fraction.isdigit():
        raise ValueError(message)

    rate_bp = int(whole) * 100 + int((fraction + "00")[:2])
    if rate_bp > 2_000:
        raise ValueError(message)
    return rate_bp


def balance_after(principal, rate_bp, months):
    """Trả về số dư sau một số tháng tính lãi nhập gốc."""
    if months < 0:
        raise ValueError("Số tháng không được âm")
    if months == 0:
        return principal

    monthly_interest = principal * rate_bp // 120_000
    return balance_after(principal + monthly_interest, rate_bp, months - 1)


def months_to_reach(principal, rate_bp, target, months=0):
    """Tìm số tháng ít nhất để đạt mục tiêu, tối đa 600 tháng."""
    if principal >= target:
        return months
    if months >= MAX_MONTHS:
        raise ValueError("Cần hơn 600 tháng để đạt mục tiêu")

    monthly_interest = principal * rate_bp // 120_000
    if monthly_interest == 0:
        raise ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")

    return months_to_reach(
        principal + monthly_interest, rate_bp, target, months + 1
    )


def yearly_table(principal, rate_bp, years):
    """Tạo danh sách số dư cuối mỗi năm bằng đệ quy."""
    if years < 0:
        raise ValueError("Số năm không được âm")
    if years == 0:
        return []

    year_end_balance = balance_after(principal, rate_bp, 12)
    return [year_end_balance] + yearly_table(
        year_end_balance, rate_bp, years - 1
    )
