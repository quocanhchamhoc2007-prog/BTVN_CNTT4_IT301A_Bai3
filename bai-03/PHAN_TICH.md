# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `make_orders()` | Không có | Trả về danh sách 9 đơn thuốc mẫu | Không có |
| Xem danh sách đơn | Không có | In mã đơn, trạng thái và số tiền của từng đơn | Danh sách rỗng: thông báo danh sách chưa có đơn |
| Nhận đơn | Mã đơn (str), số tiền (int) | Thêm đơn mới vào cuối danh sách | Mã đơn sai định dạng: `Mã đơn không hợp lệ.`; số tiền không phải số nguyên dương: `Số tiền không hợp lệ.` |
| Hủy đơn | Mã đơn (str) | Chuyển tất cả đơn cùng mã đang có trạng thái `MOI` thành `HUY` | Không tìm thấy đơn đang mới: `Không tìm thấy đơn hợp lệ để hủy.` |
| `compact(orders)` | Danh sách đơn (list) | Dồn các đơn `MOI` lên đầu, giữ nguyên thứ tự; trả về vị trí kết thúc và số lần gán | Danh sách rỗng hoặc không có đơn `MOI`: không báo lỗi |
| `drop_cancelled(orders)` | Danh sách đơn (list) | Xóa các đơn `HUY` tại chỗ; trả về số đơn đã bỏ | Danh sách rỗng hoặc không có đơn hủy: trả về 0 |
| `merge_duplicates(orders)` | Danh sách đơn (list) | Gộp các đơn trùng mã nằm liền nhau, giữ đơn đầu tiên; trả về số đơn đã gộp | Danh sách rỗng hoặc một đơn: không báo lỗi |
| `reverse_in_place(orders)` | Danh sách đơn (list) | Đảo thứ tự danh sách tại chỗ | Danh sách rỗng hoặc một đơn: giữ nguyên |
| Menu chính | Số nguyên từ 1 đến 5 | Thực hiện chức năng tương ứng | Lựa chọn sai: `Lựa chọn không hợp lệ.` |
| Menu dọn danh sách | Số nguyên từ 1 đến 3 | Thực hiện bỏ đơn hủy, gộp đơn trùng hoặc đảo thứ tự | Lựa chọn sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

### 2.1. Khởi tạo

1. Gọi `make_orders()` để tạo danh sách 9 đơn mẫu.
2. Hiển thị menu chính.
3. Nhận lựa chọn của người dùng.

### 2.2. Xử lý menu chính

- Chọn `1`: Hiển thị toàn bộ danh sách đơn.
- Chọn `2`: Nhập mã đơn và số tiền, kiểm tra dữ liệu rồi thêm đơn mới.
- Chọn `3`: Nhập mã đơn, tìm các đơn cùng mã đang ở trạng thái `MOI` và chuyển thành `HUY`.
- Chọn `4`: Hiển thị menu dọn danh sách.
- Chọn `5`: Kết thúc chương trình.
- Lựa chọn khác: Thông báo lỗi và quay lại menu chính.

### 2.3. Xử lý menu dọn danh sách

- Chọn `1`: Gọi `drop_cancelled(orders)`, thông báo số đơn hủy đã bỏ và số đơn còn lại.
- Chọn `2`: Gọi `merge_duplicates(orders)`, thông báo số đơn trùng đã gộp và số đơn còn lại.
- Chọn `3`: Gọi `reverse_in_place(orders)`, thông báo đã đảo thứ tự danh sách.
- Lựa chọn khác: Thông báo lỗi và quay lại menu chính.

### 2.4. Thuật toán dọn danh sách

**a. Compact – Dồn đơn MOI lên đầu**

Sử dụng hai chỉ số:

- `read_index`: Duyệt từng phần tử trong danh sách.
- `write_index`: Vị trí tiếp theo để ghi đơn `MOI`.

Các bước:

1. Khởi tạo `write_index = 0`, `assignments = 0`.
2. Duyệt danh sách bằng `read_index`.
3. Nếu đơn đang xét có trạng thái `MOI`:
   - Nếu `read_index != write_index`, gán đơn hiện tại vào vị trí `write_index` và tăng số lần gán.
   - Tăng `write_index`.
4. Kết thúc vòng lặp, trả về `write_index` và `assignments`.

**b. Drop cancelled – Bỏ đơn hủy**

1. Gọi `compact(orders)` để dồn các đơn `MOI` lên đầu.
2. Lấy vị trí kết thúc của các đơn hợp lệ.
3. Dùng `del orders[write_index:]` để xóa phần đuôi.
4. Trả về số đơn đã bỏ.

**c. Merge duplicates – Gộp đơn trùng liền nhau**

1. Nếu danh sách rỗng, trả về 0.
2. Khởi tạo `write_index = 1`.
3. Duyệt từ phần tử thứ hai.
4. So sánh mã đơn hiện tại với mã đơn ở vị trí `write_index - 1`.
5. Nếu khác nhau, giữ lại đơn hiện tại và tăng `write_index`.
6. Nếu giống nhau, bỏ qua đơn hiện tại.
7. Xóa phần đuôi bằng `del orders[write_index:]`.
8. Trả về số đơn trùng đã gộp.

**d. Reverse in place – Đảo thứ tự**

1. Khởi tạo `left = 0`, `right = len(orders) - 1`.
2. Khi `left < right`, hoán đổi hai phần tử ở hai vị trí.
3. Tăng `left`, giảm `right`.
4. Kết thúc khi hai chỉ số gặp nhau hoặc vượt qua nhau.

## 3. Chạy tay compact

Giả sử 9 đơn mẫu có trạng thái như sau:

`MOI, HUY, MOI, MOI, HUY, MOI, MOI, HUY, MOI`

Dùng `R` là chỉ số đọc, `W` là chỉ số ghi. Quy ước số lần gán chỉ tính khi `R != W`.

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 | 0 | Đơn 0 giữ nguyên | 0 |
| 1 | 1 | Đơn 1 HUY, không ghi | 0 |
| 2 | 1 | Đơn 2 chuyển về vị trí 1 | 1 |
| 3 | 2 | Đơn 3 chuyển về vị trí 2 | 2 |
| 4 | 3 | Đơn 4 HUY, không ghi | 2 |
| 5 | 3 | Đơn 5 chuyển về vị trí 3 | 3 |
| 6 | 4 | Đơn 6 chuyển về vị trí 4 | 4 |
| 7 | 5 | Đơn 7 HUY, không ghi | 4 |
| 8 | 5 | Đơn 8 chuyển về vị trí 5 | 5 |

Sau khi duyệt hết danh sách:

- Số đơn `MOI`: 6.
- Số đơn `HUY`: 3.
- Vị trí kết thúc: `write_index = 6`.
- Số lần gán: `5`.

Danh sách sau khi compact:

`[Đơn 0, Đơn 2, Đơn 3, Đơn 5, Đơn 6, Đơn 8, Đơn 6, Đơn 7, Đơn 8]`

Lưu ý: Sau khi compact, các phần tử từ vị trí 6 trở đi là dữ liệu cũ còn sót lại. Chúng không thuộc phần danh sách hợp lệ. Khi gọi `drop_cancelled`, phần đuôi này sẽ được xóa bằng một lần `del orders[6:]`.

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Có thể phải dịch gần n phần tử sau mỗi lần xóa. Trường hợp xấu có khoảng n(n-1)/2 lượt dịch | O(n²) |
| Dồn tại chỗ | Mỗi đơn được đọc tối đa một lần, mỗi đơn hợp lệ chỉ cần ghi tối đa một lần. Không phải dịch toàn bộ phần tử sau mỗi lần xóa | O(n) |

### Vì sao `del orders[k:]` ở cuối được chấp nhận?

- Các đơn cần giữ đã được dồn liên tiếp về đầu danh sách.
- Các đơn cần bỏ chỉ còn nằm ở phần đuôi.
- Chỉ cần một lần `del orders[k:]` để xóa toàn bộ phần tử thừa.
- Không phải xóa từng phần tử ở giữa danh sách.
- Việc xóa phần đuôi không làm dịch chuyển các phần tử còn lại.

Vì vậy, toàn bộ quá trình vẫn có độ phức tạp thời gian O(n), bộ nhớ phụ O(1).

### Kết luận

Sử dụng kỹ thuật hai chỉ số giúp xử lý danh sách đơn thuốc trực tiếp tại chỗ, chỉ duyệt một lượt, giữ nguyên thứ tự các đơn hợp lệ và tránh chi phí dịch chuyển phần tử nhiều lần. Phương pháp đáp ứng yêu cầu xử lý danh sách lớn 200.000 đơn.