# PHÂN TÍCH BÀI TẬP

## 1. Input / Output từng chức năng (1–5)

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Nhập tiền gửi và lãi suất** | Tiền gửi: số nguyên từ 1.000.000 đến 10.000.000.000 đồng.<br>Lãi suất: số từ 0 đến 20%/năm, tối đa 2 chữ số thập phân. | `Đã lưu: gửi <tiền>đ, lãi <lãi suất>%/năm.` | Tiền sai: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`.<br>Lãi suất sai: `Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân`.<br>Không lưu nếu một trong hai dữ liệu sai. |
| **2. Số dư sau n tháng** | Số tháng: số nguyên từ 1 đến 600. | `Sau <n> tháng: <số dư>đ` | Chưa nhập chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`<br>Tháng sai: `Lỗi: Số tháng phải là số nguyên từ 1 đến 600` |
| **3. Số tháng để đạt mục tiêu** | Mục tiêu: số nguyên từ 1.000.000 đến 10.000.000.000 đồng. | `Cần <k> tháng để đạt <tiền>.` Mục tiêu không lớn hơn tiền gửi thì `k = 0`. | Chưa nhập chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`<br>Mục tiêu sai: báo lỗi số tiền.<br>Lãi tháng bằng 0: `Số dư không tăng, không bao giờ đạt mục tiêu`.<br>Quá 600 tháng: `Cần hơn 600 tháng để đạt mục tiêu` |
| **4. Bảng số dư cuối mỗi năm** | Số năm: số nguyên từ 1 đến 50. | Mỗi năm in một dòng: `Năm <i>: <tiền>` | Chưa nhập chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`<br>Số năm sai: `Lỗi: Số năm phải là số nguyên từ 1 đến 50` |
| **5. Thoát** | Chọn số `5`. | In lời cảm ơn và kết thúc chương trình. | Chọn ngoài khoảng 1–5: `Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu. |

## 2. Luồng hoạt động của chương trình

1. Hiện menu và nhận lựa chọn.
2. Kiểm tra lựa chọn; nếu chọn chức năng 1 thì kiểm tra rồi lưu tiền gửi và lãi suất.
3. Với chức năng 2–4, kiểm tra đã có thông tin chức năng 1 chưa.
4. Nhận và kiểm tra dữ liệu của chức năng được chọn, sau đó tính và in kết quả.
5. Nếu dữ liệu sai, in thông báo lỗi rồi quay lại menu. Chọn 5 thì kết thúc.

## 3. Giải thích 3 hàm đệ quy

### `balance_after`
- **Trường hợp dừng:** Đã tính đủ số tháng thì trả về số dư.
- **Bước gọi đệ quy:** Tính lãi tháng, cộng vào số dư và gọi lại với số tháng giảm 1.
- **Vì sao chắc chắn dừng:** Số tháng giảm dần về 0, kể cả khi lãi bằng 0.

### `months_to_reach`
- **Trường hợp dừng:** Đạt mục tiêu thì trả về số tháng; lãi tháng bằng 0 hoặc vượt giới hạn 600 tháng thì báo lỗi.
- **Bước gọi đệ quy:** Cộng lãi vào số dư rồi gọi lại với số tháng tăng 1.
- **Vì sao chắc chắn dừng:** Số tháng tăng đến tối đa 600; nếu lãi bằng 0 thì báo lỗi ngay.

### `yearly_table`
- **Trường hợp dừng:** Đã tính đủ số năm thì trả về danh sách rỗng.
- **Bước gọi đệ quy:** Tính số dư sau 12 tháng, thêm vào kết quả rồi gọi lại với số năm giảm 1.
- **Vì sao chắc chắn dừng:** Số năm giảm dần về 0, kể cả khi lãi bằng 0.

## 4. Độ sâu đệ quy của `months_to_reach` và giới hạn 600 tháng

Hàm bắt đầu ở tháng 0 và dừng khi đạt mục tiêu hoặc chạm tháng 600. Vì vậy, tối đa có 601 lần gọi tính cả lần đầu; giới hạn này tránh gọi đệ quy quá sâu và gây `RecursionError`.
