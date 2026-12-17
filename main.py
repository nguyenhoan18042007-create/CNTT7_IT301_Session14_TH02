"""Chương trình menu dòng lệnh bán hàng Phúc Long. Chạy: python main.py"""
from ban_hang import make_menu, money, sell, shift_report, best_sellers


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHÚC LONG - QUẦY BÁN =====")
    print("1. Xem thực đơn")
    print("2. Bán món")
    print("3. Thống kê ca")
    print("4. Món bán chạy nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    menu = make_menu()
    sales = {}
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                for code, (name, price) in menu.items():
                    print(f"{code} | {name} | {money(price)}đ")
            elif choice == "2":
                name, qty = sell(menu, sales, input("Mã món: "), input("Số ly: "))
                print(f"Đã bán {name}. Trong ca: {qty} ly")
            elif choice == "3":
                print("\n".join(shift_report(menu, sales)))
            elif choice == "4":
                names, qty = best_sellers(menu, sales)
                print(f"Bán chạy nhất: {', '.join(names)} ({qty} ly)")
            elif choice == "5":
                print("Đã chốt ca. Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
