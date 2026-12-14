"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền].
Các thao tác dọn danh sách làm TẠI CHỖ, trong MỘT lượt duyệt.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000],
    ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000],
    ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """120000 -> '120.000đ'."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới vào cuối danh sách."""

    # Kiểm tra mã đơn: PC + 4 chữ số.
    if (
        not isinstance(code, str)
        or len(code) != 6
        or code[:2] != "PC"
        or not code[2:].isdigit()
    ):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    # Kiểm tra số tiền là số nguyên dương.
    if (
        not isinstance(amount_text, str)
        or not amount_text.isdigit()
        or int(amount_text) <= 0
    ):
        raise ValueError("Số tiền phải là số nguyên dương")

    amount = int(amount_text)

    # Thêm đơn mới vào cuối danh sách.
    orders.append([code, "MOI", amount])


def cancel_order(orders, code):
    """Hủy tất cả đơn đang MOI có mã tương ứng."""

    cancelled = 0

    for order in orders:
        if order[0] == code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled += 1

    if cancelled == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")

    return cancelled


def compact(orders):
    """Dồn đơn MOI lên đầu danh sách tại chỗ."""

    write_index = 0
    assignments = 0

    # Duyệt danh sách một lần.
    for read_index in range(len(orders)):

        if orders[read_index][1] == "MOI":

            # Chỉ gán khi vị trí đọc khác vị trí ghi.
            if read_index != write_index:
                orders[write_index] = orders[read_index]
                assignments += 1

            write_index += 1

    return write_index, assignments


def drop_cancelled(orders):
    """Bỏ tất cả đơn HUY bằng cách dồn rồi cắt phần đuôi."""

    original_length = len(orders)

    # Dồn các đơn MOI lên đầu.
    remaining, _ = compact(orders)

    # Xóa toàn bộ phần đuôi chỉ bằng một lần.
    del orders[remaining:]

    return original_length - remaining


def merge_duplicates(orders):
    """Gộp các đơn trùng mã nằm liền nhau."""

    if len(orders) <= 1:
        return 0

    write_index = 1

    # Duyệt từ phần tử thứ hai.
    for read_index in range(1, len(orders)):

        # So sánh với đơn gần nhất được giữ lại.
        if orders[read_index][0] != orders[write_index - 1][0]:

            # Ghi đơn nếu vị trí đọc và ghi khác nhau.
            if read_index != write_index:
                orders[write_index] = orders[read_index]

            write_index += 1

    # Tính số đơn trùng đã bỏ.
    removed = len(orders) - write_index

    # Cắt phần đuôi một lần.
    del orders[write_index:]

    return removed


def reverse_in_place(orders):
    """Đảo thứ tự danh sách bằng hai chỉ số."""

    left = 0
    right = len(orders) - 1

    while left < right:

        # Hoán đổi hai phần tử ở hai đầu.
        orders[left], orders[right] = orders[right], orders[left]

        left += 1
        right -= 1