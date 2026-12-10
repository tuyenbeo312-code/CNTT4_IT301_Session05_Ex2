"""Bộ kiểm thử ngắn cho các phép tính và chương trình menu."""

import inspect
import os
import subprocess
import sys
import threading

import tiet_kiem
from tiet_kiem import balance_after, months_to_reach, yearly_table


def recursive_only(function):
    """Kiểm tra hàm gọi lại chính nó và không có vòng lặp."""
    body = inspect.getsource(function).split('"""', 2)[-1]
    assert function.__name__ + "(" in body, f"{function.__name__} phải dùng đệ quy"
    assert "for " not in body and "while " not in body, (
        f"{function.__name__} không được dùng vòng lặp"
    )


def raises(message, task):
    try:
        task()
    except ValueError as error:
        assert str(error) == message
        return
    raise AssertionError(f'Phải báo lỗi "{message}"')


def run_limited(task, seconds, message):
    result = []
    errors = []

    def run_task():
        try:
            result.append(task())
        except BaseException as error:
            errors.append(error)

    worker = threading.Thread(target=run_task, daemon=True)
    worker.start()
    worker.join(seconds)
    if errors:
        raise errors[0]
    assert result, message
    return result[0]


def catch_error(task):
    try:
        task()
    except ValueError as error:
        return str(error)
    return None


def check_balance():
    assert balance_after(100_000_000, 650, 0) == 100_000_000
    assert balance_after(100_000_000, 650, 1) == 100_541_666
    assert balance_after(100_000_000, 650, 12) == 106_697_178
    assert balance_after(5_000_000, 0, 24) == 5_000_000
    recursive_only(tiet_kiem.balance_after)


def check_months():
    assert months_to_reach(100_000_000, 650, 100_000_000) == 0
    assert months_to_reach(100_000_000, 650, 120_000_000) == 34
    recursive_only(tiet_kiem.months_to_reach)


def check_never():
    message = "Số dư không tăng, không bao giờ đạt mục tiêu"
    raises(message, lambda: months_to_reach(1_000_000, 0, 2_000_000))
    raises(message, lambda: months_to_reach(100_000, 1, 200_000))


def check_too_long():
    result = run_limited(
        lambda: catch_error(
            lambda: months_to_reach(1_000_000, 650, 10_000_000_000)
        ),
        2,
        "Tính toán vượt quá 2 giây",
    )
    assert result == "Cần hơn 600 tháng để đạt mục tiêu", result


def check_table():
    assert yearly_table(100_000_000, 650, 3) == [
        106_697_178,
        113_842_881,
        121_467_143,
    ]
    assert yearly_table(100_000_000, 650, 0) == []
    assert len(yearly_table(1_000_000, 2_000, 50)) == 50
    recursive_only(tiet_kiem.yearly_table)


def check_cli():
    keys = [
        "2",
        "1",
        "100000000",
        "6,5",
        "2",
        "12",
        "3",
        "120000000",
        "4",
        "3",
        "4",
        "51",
        "3",
        "100000000000",
        "3",
        "abc",
        "3",
        "100000000",
        "1",
        "100000000000",
        "1",
        "1000000",
        "0",
        "3",
        "2000000",
        "2",
        "601",
        "1",
        "5000000",
        "25",
        "abc",
        "5",
    ]
    environment = dict(os.environ, PYTHONIOENCODING="utf-8")
    process = subprocess.run(
        [sys.executable, "main.py"],
        input="\n".join(keys) + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=10,
        env=environment,
    )
    assert process.returncode == 0, process.stderr
    assert "Traceback" not in process.stderr, process.stderr

    expected_lines = [
        "Chưa nhập tiền gửi và lãi suất (chức năng 1).",
        "Đã lưu: gửi 100.000.000đ, lãi 6.50%/năm.",
        "Sau 12 tháng: 106.697.178đ",
        "Cần 34 tháng để đạt 120.000.000đ.",
        "Năm 3: 121.467.143đ",
        "Lỗi: Số năm phải là số nguyên từ 1 đến 50",
        "Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000",
        "Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000",
        "Cần 0 tháng để đạt 100.000.000đ.",
        "Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000",
        "Đã lưu: gửi 1.000.000đ, lãi 0.00%/năm.",
        "Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu",
        "Lỗi: Số tháng phải là số nguyên từ 1 đến 600",
        "Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân",
        "Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!",
    ]
    position = 0
    for line in expected_lines:
        found = process.stdout.find(line, position)
        assert found >= 0, f'Không thấy "{line}" hoặc sai thứ tự'
        position = found + len(line)


CHECKS = [
    ("Số dư sau n tháng (đệ quy)", check_balance),
    ("Số tháng để đạt mục tiêu (đệ quy)", check_months),
    ("Lãi bằng 0 thì dừng ngay", check_never),
    ("Giới hạn 600 tháng, không RecursionError", check_too_long),
    ("Bảng số dư mỗi năm (đệ quy)", check_table),
    ("Chạy thử main.py với dữ liệu đúng và sai", check_cli),
]


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    passed = 0
    for name, check in CHECKS:
        try:
            check()
            print("ĐẠT      |", name)
            passed += 1
        except Exception as error:
            print("CHƯA ĐẠT |", name, "-", type(error).__name__, error)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")
