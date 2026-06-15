"""
main.py
Điểm khởi động chương trình — hiển thị Menu CLI và điều phối các chức năng
của hệ thống Highlands Mini POS.
Không dùng class, package (import), hằng số.
"""

from pos_logic import (
    view_menu,
    add_to_order,
    view_order,
    checkout,
    exit_shift,
)

menu_banner = """
========== HIGHLANDS MINI POS ==========
1. Xem thực đơn
2. Thêm món vào giỏ
3. Xem giỏ hàng & Tính tổng tiền
4. Thanh toán & Xóa giỏ hàng
5. Thoát ca làm việc
========================================"""


def display_main_menu():
    """In banner menu chính ra Terminal."""
    print(menu_banner)


def get_user_choice():
    """
    Đọc lựa chọn từ nhân viên thu ngân.

    Returns:
        Chuỗi lựa chọn (chưa validate — validate ở run_pos_system).
    """
    return input("Chọn chức năng (1-5): ").strip()


def run_pos_system():
    """
    Vòng lặp chính của chương trình POS.
    Điều phối tới từng chức năng tương ứng theo lựa chọn của người dùng.
    """
    while True:
        display_main_menu()
        choice = get_user_choice()

        if choice == "1":
            view_menu()
        elif choice == "2":
            add_to_order()
        elif choice == "3":
            view_order()
        elif choice == "4":
            checkout()
        elif choice == "5":
            exit_shift()
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.\n")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    run_pos_system()
