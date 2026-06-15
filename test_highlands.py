"""
test_highlands.py
Unit tests kiểm thử logic nghiệp vụ của Highlands Mini POS.
Chạy bằng lệnh: python test_highlands.py
Không dùng class, package unittest, hằng số.
"""

from pos_logic import (
    drink_menu,
    calculate_total,
    validate_quantity,
    validate_drink_code,
)


# ---------------------------------------------------------------------------
# Hàm hỗ trợ in kết quả test
# ---------------------------------------------------------------------------
def assert_equal(test_name, actual, expected):
    """So sánh actual với expected và in kết quả."""
    if actual == expected:
        print(f"  [PASS] {test_name}")
    else:
        print(f"  [FAIL] {test_name}")
        print(f"         Kỳ vọng : {expected}")
        print(f"         Thực tế : {actual}")


def assert_raises(test_name, func, expected_exception, *args):
    """Kiểm tra hàm func có ném ra expected_exception hay không."""
    try:
        func(*args)
        print(f"  [FAIL] {test_name} — Không có exception nào được ném ra!")
    except expected_exception:
        print(f"  [PASS] {test_name}")
    except Exception as exc:
        print(f"  [FAIL] {test_name} — Sai loại exception: {type(exc).__name__}: {exc}")


# ---------------------------------------------------------------------------
# Test 1: Tính tổng tiền
# ---------------------------------------------------------------------------
def test_calculate_total():
    """
    Truyền một giỏ hàng giả (mock list) vào calculate_total và kiểm tra
    xem tổng tiền có bằng 125,000 VNĐ không.

    Mock data:
        - 2 x Phin Sữa Đá  (P1): 2 × 35,000 = 70,000 VNĐ
        - 1 x Freeze Trà Xanh (F1): 1 × 55,000 = 55,000 VNĐ
        => Tổng: 125,000 VNĐ
    """
    mock_order = [
        {
            "code": "P1",
            "name": drink_menu["P1"]["name"],
            "price": drink_menu["P1"]["price"],
            "quantity": 2,
        },
        {
            "code": "F1",
            "name": drink_menu["F1"]["name"],
            "price": drink_menu["F1"]["price"],
            "quantity": 1,
        },
    ]
    result = calculate_total(mock_order)
    assert_equal("test_calculate_total — tổng tiền = 125,000 VNĐ", result, 125000)


# ---------------------------------------------------------------------------
# Test 2: Kiểm tra ValueError khi số lượng âm
# ---------------------------------------------------------------------------
def test_invalid_quantity():
    """
    Truyền số lượng âm (-1) vào validate_quantity và kiểm tra xem hàm
    có ném ra ValueError hay không.
    """
    assert_raises(
        "test_invalid_quantity — số lượng âm phải raise ValueError",
        validate_quantity,
        ValueError,
        "-1",
    )


# ---------------------------------------------------------------------------
# Test bổ sung: Số lượng bằng 0 cũng phải raise ValueError
# ---------------------------------------------------------------------------
def test_zero_quantity_raises_error():
    """Số lượng = 0 phải bị từ chối."""
    assert_raises(
        "test_zero_quantity_raises_error — số lượng 0 phải raise ValueError",
        validate_quantity,
        ValueError,
        "0",
    )


# ---------------------------------------------------------------------------
# Test bổ sung: Nhập chữ thay vì số phải raise ValueError
# ---------------------------------------------------------------------------
def test_non_integer_quantity_raises_value_error():
    """Nhập 'hai' thay vì 2 phải raise ValueError."""
    assert_raises(
        "test_non_integer_quantity — chuỗi 'hai' phải raise ValueError",
        validate_quantity,
        ValueError,
        "hai",
    )


# ---------------------------------------------------------------------------
# Test bổ sung: Giỏ hàng rỗng phải trả về 0
# ---------------------------------------------------------------------------
def test_calculate_total_empty_order():
    """Giỏ hàng rỗng phải trả về tổng tiền = 0."""
    assert_equal("test_calculate_total_empty_order — giỏ rỗng = 0", calculate_total([]), 0)


# ---------------------------------------------------------------------------
# Test bổ sung: Mã đồ uống không tồn tại phải raise ValueError
# ---------------------------------------------------------------------------
def test_invalid_drink_code():
    """Mã đồ uống không có trong thực đơn phải raise ValueError."""
    assert_raises(
        "test_invalid_drink_code — mã 'XX' không tồn tại phải raise ValueError",
        validate_drink_code,
        ValueError,
        "XX",
    )


# ---------------------------------------------------------------------------
# Test bổ sung: Mã đồ uống hợp lệ (không phân biệt hoa thường)
# ---------------------------------------------------------------------------
def test_valid_drink_code_case_insensitive():
    """Mã 'p1' (thường) vẫn phải nhận diện đúng thành 'P1'."""
    code, info = validate_drink_code("p1")
    assert_equal(
        "test_valid_drink_code_case_insensitive — 'p1' -> 'P1'",
        code,
        "P1",
    )


# ---------------------------------------------------------------------------
# Chạy tất cả test
# ---------------------------------------------------------------------------
def run_all_tests():
    """Chạy toàn bộ các hàm test và in kết quả ra Terminal."""
    print("\n========== CHẠY UNIT TESTS HIGHLANDS POS ==========")
    test_calculate_total()
    test_invalid_quantity()
    test_zero_quantity_raises_error()
    test_non_integer_quantity_raises_value_error()
    test_calculate_total_empty_order()
    test_invalid_drink_code()
    test_valid_drink_code_case_insensitive()
    print("====================================================\n")


if __name__ == "__main__":
    run_all_tests()
