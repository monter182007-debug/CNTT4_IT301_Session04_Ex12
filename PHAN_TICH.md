# Phân tích và thiết kế: tóm tắt lịch sử nạp tiền tự động

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| compress | List chuỗi | List cặp (trạng thái, số lần). | Chuẩn hóa chữ/khoảng trắng; chỉ gộp trạng thái liền nhau; rỗng -> []; 504 trạng thái -> 3 nhóm, không sửa list gốc. |
| longest_fail_streak | List chuỗi | Số nguyên: FAIL liền nhau dài nhất. | Không có FAIL hoặc rỗng -> 0; hai chuỗi FAIL mẫu -> 3 và 2; lịch sử 504 trạng thái -> 4. |
| summary | List chuỗi | Chuỗi tóm tắt các nhóm. | FAIL dài nhất >= 3 thì thêm cảnh báo; rỗng -> "Chưa có giao dịch". |

## 2. Ba câu hỏi kiểm tra cho compress

1. List rỗng là trường hợp cơ sở, trả về [].
2. Nén phần còn lại; nếu trạng thái đầu giống nhóm đầu thì tăng số đếm, nếu không thì thêm nhóm mới.
3. Mỗi lần gọi dùng statuses[1:], nên list ngắn dần đến rỗng. Không sửa list đầu vào.

## 3. Chạy tay compress(["OK", "ok", "FAIL"])

| Tầng | Phần còn lại đã nén | Trạng thái đầu | Kết quả sau khi ghép |
|---|---|---|---|
| compress(["FAIL"]) | [] | FAIL | [("FAIL", 1)] |
| compress(["ok", "FAIL"]) | [("FAIL", 1)] | OK | [("OK", 1), ("FAIL", 1)] |
| compress(["OK", "ok", "FAIL"]) | [("OK", 1), ("FAIL", 1)] | OK | [("OK", 2), ("FAIL", 1)] |

## 4. Hai trường hợp của phần ghép

- Cùng trạng thái: tạo list mới, tăng số đếm nhóm đầu rồi nối phần còn lại.
- Khác trạng thái: tạo nhóm (trạng thái đầu, 1) rồi nối với kết quả bên dưới.

Cả hai cách đều không sửa list ở tầng dưới.

## 5. Cách viết longest_fail_streak

Nên xét trực tiếp từng trạng thái đã chuẩn hóa, giữ số FAIL hiện tại và dài nhất. Không cần tạo kết quả compress trung gian.

## 6. Lịch sử 1.100 dòng

Đệ quy bỏ từng phần tử tạo khoảng 1.100 tầng, dễ gây RecursionError. Có thể chia list đôi, nén từng nửa rồi ghép; độ sâu còn O(log n). Nếu không bắt buộc đệ quy, dùng vòng lặp sẽ phù hợp hơn.

## 7. Độ phức tạp

### Bộ test tối thiểu

| # | Đầu vào | Kết quả mong đợi (tính tay) | Kết quả thực tế |
|---|---|---|---|
| 1 | ["ok ", " OK", "Ok"] | Nén: [("OK", 3)]; FAIL dài nhất: 0; tóm tắt: "OK x3" | Chưa chạy: hàm đang là NotImplementedError. |
| 2 | ["OK", "FAIL", "OK"] | 3 nhóm; FAIL dài nhất: 1; không cảnh báo | Chưa chạy: hàm đang là NotImplementedError. |
| 3 | ["OK", "FAIL", "fail", "FAIL ", "OK"] | FAIL dài nhất: 3; có cảnh báo | Chưa chạy: hàm đang là NotImplementedError. |
| 4 | ["FAIL", "OK", "FAIL", "FAIL"] | FAIL dài nhất: 2; không cảnh báo | Chưa chạy: hàm đang là NotImplementedError. |
| 5 | [] | Nén: []; tóm tắt: "Chưa có giao dịch" | Chưa chạy: hàm đang là NotImplementedError. |
| 6 | 300 OK, 4 FAIL, 200 OK | 3 nhóm; FAIL dài nhất: 4; list gốc không đổi | Chưa chạy: hàm đang là NotImplementedError. |

### Big-O của compress

Mỗi tầng cắt và nối list tốn tối đa O(n), có n tầng: thời gian O(n^2). Các lát cắt còn được giữ khi đệ quy nên bộ nhớ phụ có thể là O(n^2); riêng call stack là O(n).
