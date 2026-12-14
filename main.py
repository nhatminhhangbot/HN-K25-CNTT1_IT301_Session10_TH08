"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shop = Shop()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(f"Công thức: {shop.formula}")
            for product_code, product_name, base_price, discounted_price in promo_prices(shop):
                print(
                    f"{product_code} | {product_name} | {money(base_price)} -> {money(discounted_price)}")

        elif choice == "2":
            formula_input = input("Công thức: ")
            try:
                applied_formula = set_formula(shop, formula_input)
                print(f"Đã áp dụng: {applied_formula}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            print("1. Giải pháp 1")
            print("2. Giải pháp 2")
            method_choice = input("Chọn giải pháp (1-2): ").strip()
            if method_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue
            formula_input = input("Công thức: ")
            price_input = input("Giá gốc: ").strip()
            try:
                if not price_input.isdigit():
                    raise ValueError("Giá gốc phải là số nguyên không âm")
                sample_price = int(price_input)
                eval_fn = eval_v1 if method_choice == "1" else eval_v2
                computed_price = eval_fn(formula_input, sample_price)
                print(f"Kết quả: {money(computed_price)}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            rows = benchmark(SIZES)
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for operator_count, ms_v1, ms_v2 in rows:
                print(f"{operator_count} | {ms_v1:.1f} | {ms_v2:.1f}")

        elif choice == "5":
            print("Đã lưu công thức. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
