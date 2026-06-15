"""
pos_logic.py
Module chứa dữ liệu thực đơn và toàn bộ hàm xử lý nghiệp vụ
cho hệ thống Highlands Mini POS.
Không dùng class, package (import), hằng số.
"""

# ---------------------------------------------------------------------------
# Dữ liệu thực đơn (Menu) — dùng biến thường thay vì hằng số
# ---------------------------------------------------------------------------
drink_menu = {
    "P1": {"name": "Phin Sữa Đá",     "price": 35000},
    "F1": {"name": "Freeze Trà Xanh",  "price": 55000},
    "T1": {"name": "Trà Sen Vàng",     "price": 45000},
}

# Giỏ hàng hiện tại — mỗi phần tử là dict {"code", "name", "price", "quantity"}
current_order = []


# ---------------------------------------------------------------------------
# Chức năng 1 — Xem thực đơn
# ---------------------------------------------------------------------------
def view_menu():
    """In danh sách đồ uống có sẵn ra Terminal."""
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, info in drink_menu.items():
        print(f"[{code}] - {info['name']} - {info['price']:,} VNĐ")
    print()


# ---------------------------------------------------------------------------
# Chức năng 2 — Thêm món vào giỏ
# ---------------------------------------------------------------------------
def validate_drink_code(drink_code):
    """
    Kiểm tra mã đồ uống có hợp lệ không.

    Args:
        drink_code: Mã đồ uống do nhân viên nhập (sẽ được chuẩn hoá).

    Returns:
        Tuple (code, dict thông tin đồ uống) từ drink_menu.

    Raises:
        ValueError: Nếu mã không tồn tại trong drink_menu.
    """
    code = drink_code.strip().upper()
    if code not in drink_menu:
        raise ValueError(f"Mã đồ uống '{code}' không tồn tại trong thực đơn.")
    return code, drink_menu[code]


def validate_quantity(raw_input):
    """
    Chuyển đổi và kiểm tra số lượng đầu vào.

    Args:
        raw_input: Chuỗi số lượng do nhân viên nhập.

    Returns:
        Số nguyên dương hợp lệ.

    Raises:
        ValueError: Nếu raw_input không phải số nguyên hoặc số lượng <= 0.
    """
    quantity = int(raw_input)          # Có thể raise ValueError nếu không phải số
    if quantity <= 0:
        raise ValueError(f"Số lượng phải lớn hơn 0, nhận được: {quantity}")
    return quantity


def add_to_order():
    """
    Xử lý luồng thêm món vào giỏ hàng (Chức năng 2).
    Bắt đầy đủ các ngoại lệ: ValueError.
    """
    print("\n--- THÊM MÓN VÀO GIỎ ---")
    raw_code = input("Nhập mã đồ uống: ")

    # --- Kiểm tra mã đồ uống ---
    try:
        code, item_info = validate_drink_code(raw_code)
    except ValueError as exc:
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
        print(f"  Chi tiết lỗi: {exc}")
        return

    # --- Kiểm tra số lượng ---
    raw_qty = input("Nhập số lượng: ")
    try:
        quantity = validate_quantity(raw_qty)
    except ValueError as exc:
        print(f"Số lượng không hợp lệ: {exc}")
        return

    # --- Thêm vào giỏ hàng ---
    current_order.append({
        "code":     code,
        "name":     item_info["name"],
        "price":    item_info["price"],
        "quantity": quantity,
    })
    print(f"Đã thêm {quantity} x {item_info['name']} vào giỏ hàng.")


# ---------------------------------------------------------------------------
# Chức năng 3 — Xem giỏ hàng & Tính tổng tiền
# ---------------------------------------------------------------------------
def calculate_total(order):
    """
    Tính tổng tiền của một đơn hàng.

    Args:
        order: Danh sách các món (mỗi phần tử là dict với 'price' và 'quantity').

    Returns:
        Tổng tiền (int, đơn vị VNĐ).
    """
    return sum(item["price"] * item["quantity"] for item in order)


def view_order():
    """In chi tiết giỏ hàng và tổng tiền ra Terminal (Chức năng 3)."""
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    header = f"{'Mã SP':<6}| {'Tên đồ uống':<22}| {'Đơn giá':<10}| {'Số lượng':<10}| {'Thành tiền'}"
    separator = "-" * 64
    print(header)
    print(separator)

    for item in current_order:
        subtotal = item["price"] * item["quantity"]
        print(
            f"{item['code']:<6}| {item['name']:<22}| "
            f"{item['price']:>8,} | {item['quantity']:<10}| "
            f"{subtotal:,} VNĐ"
        )

    print(separator)
    total = calculate_total(current_order)
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")
    print()


# ---------------------------------------------------------------------------
# Chức năng 4 — Thanh toán & Xóa giỏ hàng
# ---------------------------------------------------------------------------
def checkout():
    """
    Xử lý luồng thanh toán (Chức năng 4).
    Yêu cầu xác nhận trước khi xoá giỏ hàng.
    """
    global current_order

    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    total = calculate_total(current_order)
    print("\n--- THANH TOÁN ---")
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")

    confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ").strip().lower()

    if confirm == "y":
        print("Thanh toán thành công.")
        current_order = []
        print("Giỏ hàng đã được làm trống.")
    elif confirm == "n":
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


# ---------------------------------------------------------------------------
# Chức năng 5 — Thoát ca làm việc
# ---------------------------------------------------------------------------
def exit_shift():
    """Kết thúc ca làm việc và thoát chương trình (Chức năng 5)."""
    print("Đã thoát ca làm việc. Hẹn gặp lại!")
