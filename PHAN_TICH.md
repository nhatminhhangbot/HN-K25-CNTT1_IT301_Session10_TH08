# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng                    | Dữ liệu nhập (kiểu)                                                                                                              | Kết quả in ra khi hợp lệ                                                                               | Thông báo trong các bẫy                                                                                                                                                                                                                                                                                |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Menu chính                   | Lựa chọn chức năng (`str`: `"1"` đến `"5"`)                                                                                      | Chuyển sang thực thi chức năng tương ứng                                                               | Nhập ngoài `1..5`, chữ cái (`"x"`), hoặc bấm Enter trống: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`                                                                                                                                                                                        |
| 1. Xem giá khuyến mãi        | Không nhập thêm (dùng `shop.formula` và `shop.products` có sẵn)                                                                  | Dòng `Công thức: <công thức>` và danh sách từng sản phẩm dạng `<mã> \| <tên> \| <giá gốc> -> <giá KM>` | Không có bẫy nhập liệu vì công thức đang lưu đã được kiểm duyệt hợp lệ từ trước                                                                                                                                                                                                                        |
| 2. Đổi công thức             | Chuỗi công thức mới (`str`, ví dụ: `"gia 90 * 100 /"`)                                                                           | Chuẩn hóa khoảng trắng, lưu vào `shop.formula` và in: `Đã áp dụng: <công thức chuẩn hóa>`              | Giữ nguyên công thức cũ và in:<br>- Công thức trống, thiếu/thừa toán hạng, phần lạ (`%`, `-5`): `Lỗi: Biểu thức không hợp lệ`<br>- Chia cho 0 theo thứ tự tính: `Lỗi: Không chia được cho 0`<br>- Giá sản phẩm bị âm: `Lỗi: Giá sau khuyến mãi của <mã> bị âm`                                         |
| 3. Thử công thức với một giá | - Chọn giải pháp (`str`: `"1"` hoặc `"2"`)<br>- Công thức cần thử (`str`)<br>- Giá gốc thử nghiệm (`str` ép kiểu `int` không âm) | Tính bằng giải pháp đã chọn và in: `Kết quả: <giá sau tính định dạng tiền>` (ví dụ: `Kết quả: 501đ`)   | - Chọn giải pháp khác `"1"`, `"2"` (ví dụ `"x"`): `Lựa chọn không hợp lệ.` (quay lại menu chính)<br>- Công thức sai cú pháp/phần lạ: `Lỗi: Biểu thức không hợp lệ`<br>- Chia cho 0: `Lỗi: Không chia được cho 0`<br>- Giá gốc không phải số nguyên không âm: `Lỗi: Giá gốc phải là số nguyên không âm` |
| 4. Đo so sánh hai giải pháp  | Không nhập thêm (chạy tự động với `n = 1000, 2000, 4000`)                                                                        | Bảng tiêu đề `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` và 3 dòng số đo thời gian thực thi            | Không có bẫy nhập liệu                                                                                                                                                                                                                                                                                 |
| 5. Thoát                     | Lựa chọn `"5"` tại menu chính                                                                                                    | In `Đã lưu công thức. Tạm biệt!` và kết thúc chương trình                                              | Không có                                                                                                                                                                                                                                                                                               |

## 2. Luồng chương trình

1. Khởi tạo `shop = Shop()` (3 sản phẩm mẫu, công thức ban đầu `"gia"`), mở vòng lặp `while True`.
2. In menu chính (`show_menu()`), đọc lựa chọn và xử lý theo nhánh:
   - `"1"`: In công thức hiện tại và danh sách giá khuyến mãi từng sản phẩm qua `promo_prices(shop)`.
   - `"2"`: Nhập công thức mới, gọi `set_formula(shop, text)`; hợp lệ thì in `Đã áp dụng: <công thức>`, lỗi thì giữ công thức cũ và in `Lỗi: <thông báo>`.
   - `"3"`: Chọn giải pháp `1` hoặc `2` (sai thì in `Lựa chọn không hợp lệ.` rồi quay lại menu chính); nhập công thức và giá gốc nguyên không âm, gọi `eval_v1` hoặc `eval_v2`, in `Kết quả: <tiền>` hoặc `Lỗi: <thông báo>`.
   - `"4"`: Gọi `benchmark((1000, 2000, 4000))` và in bảng thời gian `ms` của hai giải pháp.
   - `"5"`: In `Đã lưu công thức. Tạm biệt!` và thoát vòng lặp.
   - Khác `"1".."5"`: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.
3. Lặp lại bước 2 cho đến khi chọn `"5"`.

## 3. Hai giải pháp

### Giải pháp 1: Rút gọn danh sách lặp đi lặp lại (Giảm dần tại chỗ)

- **Ý tưởng:** Tách biểu thức thành danh sách token qua `to_tokens(text, price)`. Lặp khi danh sách còn hơn 1 phần tử: tìm toán tử đầu tiên ở vị trí `i` (nếu `i < 2` hoặc thiếu toán hạng thì báo `Biểu thức không hợp lệ`), lấy hai toán hạng đứng trước `tokens[i - 2]` và `tokens[i - 1]`, tính bằng `apply(op, a, b)` rồi thay cụm 3 phần tử bằng kết quả vừa tính và ghép lại danh sách mới.

- **Chạy tay trên `gia 3 + 2 * 1 - 4 /` với `gia = 1.000`:**
  - Ban đầu: `[1000, 3, "+", 2, "*", 1, "-", 4, "/"]`
  - Gặp `"+"`: `1000 + 3 = 1003` -> `[1003, 2, "*", 1, "-", 4, "/"]`
  - Gặp `"*"`: `1003 * 2 = 2006` -> `[2006, 1, "-", 4, "/"]`
  - Gặp `"-"`: `2006 - 1 = 2005` -> `[2005, 4, "/"]`
  - Gặp `"/"`: `2005 // 4 = 501` -> `[501]`, trả về `501`.

- **Mã giả:**

```text
Hàm eval_v1(text, price):
    tokens = to_tokens(text, price)
    Khi độ dài(tokens) > 1:
        Tìm chỉ số i nhỏ nhất sao cho tokens[i] là toán tử
        Nếu không tìm thấy hoặc i < 2:
            Báo lỗi "Biểu thức không hợp lệ"
        a = tokens[i - 2]
        b = tokens[i - 1]
        res = apply(tokens[i], a, b)
        tokens = tokens[:i - 2] + [res] + tokens[i + 1:]
    Nếu tokens[0] là toán tử:
        Báo lỗi "Biểu thức không hợp lệ"
    Trả về tokens[0]
```

- **Số phần tử bị duyệt, chép theo `n` (công thức có `N = 2n + 1` phần tử):**
  - Mỗi bước tìm kiếm và cắt-ghép danh sách làm việc trên danh sách co dần khoảng `N` phần tử qua `n` vòng lặp.
  - Tổng số phần tử bị duyệt và bị chép lại đều theo bậc hai `O(n^2)` (xấp xỉ `n^2` đến `2n^2` thao tác).

### Giải pháp 2: Dùng ngăn xếp (Stack) duyệt một lần

- **Ý tưởng:** Tách token qua `to_tokens(text, price)` và duyệt một lượt từ trái sang phải bằng ngăn xếp `stack` (`list`). Gặp số thì đẩy vào `stack`; gặp toán tử thì kiểm tra `len(stack) >= 2` (nếu thiếu thì báo `Biểu thức không hợp lệ`), lấy `b = stack.pop()`, `a = stack.pop()`, tính `apply(op, a, b)` và đẩy kết quả lại vào `stack`. Cuối cùng nếu `len(stack) != 1` thì báo `Biểu thức không hợp lệ`, ngược lại trả về `stack[0]`.

- **Chạy tay trên `gia 3 + 2 * 1 - 4 /` với `gia = 1.000`:**
  - `1000` -> `stack = [1000]`
  - `3` -> `stack = [1000, 3]`
  - `"+"` -> `b = 3, a = 1000`, tính `1003` -> `stack = [1003]`
  - `2` -> `stack = [1003, 2]`
  - `"*"` -> `b = 2, a = 1003`, tính `2006` -> `stack = [2006]`
  - `1` -> `stack = [2006, 1]`
  - `"-"` -> `b = 1, a = 2006`, tính `2005` -> `stack = [2005]`
  - `4` -> `stack = [2005, 4]`
  - `"/"` -> `b = 4, a = 2005`, tính `501` -> `stack = [501]`, trả về `501`.

- **Mã giả:**

```text
Hàm eval_v2(text, price):
    tokens = to_tokens(text, price)
    stack = []
    Với mỗi tok trong tokens:
        Nếu tok là số nguyên:
            stack.append(tok)
        Ngược lại:
            Nếu độ dài(stack) < 2:
                Báo lỗi "Biểu thức không hợp lệ"
            b = stack.pop()
            a = stack.pop()
            stack.append(apply(tok, a, b))
    Nếu độ dài(stack) != 1:
        Báo lỗi "Biểu thức không hợp lệ"
    Trả về stack[0]
```

- **Số phần tử bị duyệt, chép theo `n` (công thức có `N = 2n + 1` phần tử):**
  - Duyệt qua `N` phần tử đúng 1 lần từ trái sang phải, nên tổng số phần tử bị duyệt là `2n + 1` (`O(n)`).
  - Không cắt lát hay sao chép lại toàn bộ danh sách; chỉ đẩy (`append`) `n + 1` số vào `stack` và lấy (`pop`) tối đa `2n` lần (tổng cộng tối đa `3n + 1` thao tác trên `stack`, độ phức tạp `O(n)`).

## 4. So sánh

| Tiêu chí              | Giải pháp 1                                                                         | Giải pháp 2                                                                              |
| --------------------- | ----------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Tốc độ (Big-O, số đo) | Bậc hai O(n^2), tăng nhanh khi n lớn (`9.4 ms` -> `94.3 ms` khi n tăng gấp 4)       | Tuyến tính O(n), nhanh hơn rõ rệt (`0.8 ms` -> `3.7 ms` khi n tăng gấp 4)                |
| Bộ nhớ phụ            | Tốn bộ nhớ cho danh sách token và sinh thêm nhiều danh sách trung gian khi cắt-ghép | Tốn bộ nhớ cho danh sách token và ngăn xếp `stack`, không tạo nhiều danh sách trung gian |
| Độ dễ đọc             | Dễ hình dung theo cách tìm toán tử đầu tiên và rút gọn từng cụm                     | Dễ hiểu theo chuẩn duyệt biểu thức hậu tố bằng ngăn xếp                                  |
| Dễ bảo trì            | Khó mở rộng toán tử khác số ngôi do phụ thuộc vị trí cắt lát `i - 2` và `i + 1`     | Dễ mở rộng và bảo trì nhờ xử lý thống nhất từng token theo ngăn xếp                      |
| Phù hợp công thức dài | Kém phù hợp do ghép nhiều chương trình khuyến mãi                                   | Phù hợp cho hệ thống thực tế, đáp ứng nhanh công thức dài (200.001 phần dưới 1 giây)     |

Phiên bản Python, máy đo: Python 3.14, Windows 10

| n     | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----- | ---------------- | ---------------- |
| 1.000 | 9.4              | 0.8              |
| 2.000 | 30.2             | 1.7              |
| 4.000 | 94.3             | 3.7              |

Lựa chọn và lý do: Chọn **Giải pháp 2** làm giải pháp chính vì cho cùng kết quả và cùng lỗi với Giải pháp 1 nhưng tốc độ tuyến tính O(n), nhanh hơn khoảng 11 đến 25 lần trong các mốc đo thực tế và xử lý mượt các công thức khuyến mãi dài mà không bị chậm.
