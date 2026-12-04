# PHÂN TÍCH VÀ THIẾT KẾ: MÃ VẬN ĐƠN J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Kiểm tra mã vận đơn | Lựa chọn (str), mã vận đơn (str) | `Mã JT8402193752 hợp lệ.` | Sai checksum: `Mã JT8402193753 sai chữ số kiểm tra.` |
| 1. Tính chữ số kiểm tra | 9 chữ số đầu (str) | `Mã đầy đủ: JT2604559019` | Không đủ 9 chữ số hoặc chứa ký tự khác số: yêu cầu nhập lại hoặc báo lỗi định dạng. |
| 2. Nhận đơn | Mã vận đơn (str), người nhận (str), danh sách đơn (list) | Thêm đơn mới vào danh sách | Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`; sai checksum: `Mã vận đơn sai chữ số kiểm tra`; mã trùng: thông báo theo docstring của `receive`; thiếu người nhận: thông báo theo docstring của `receive`. |
| 3. Kiểm tra lô mã | Chuỗi các mã cách nhau bởi dấu phẩy (str) | `Hợp lệ 2/3 mã.` | Mã sai được liệt kê theo đúng thứ tự; lô không có mã sai thì không in dòng `Mã sai`. |
| 4. Xem đơn đã nhận | Danh sách đơn (list) | Hiển thị danh sách đơn đã nhận | Danh sách rỗng: thông báo chưa có đơn hàng. |
| 5. Thoát | Lựa chọn (str) | `Đã thoát chương trình.` | Không có. |
| Menu chính | Lựa chọn (str) | Thực hiện chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| Menu phụ | Lựa chọn (str) | Thực hiện kiểm tra hoặc tính checksum | `Lựa chọn không hợp lệ.` |

**Các trường hợp dữ liệu đặc biệt:**

- Mã `jt 8402-1937-52` được chuẩn hóa thành `JT8402193752`.
- Mã thiếu hoặc thừa chữ số, không bắt đầu bằng `JT`, có chữ cái trong phần số đều bị từ chối.
- Chuỗi rỗng được giữ nguyên sau khi gọi `clean("")`.
- Mã đúng dạng nhưng sai chữ số kiểm tra vẫn bị từ chối.
- Không cho phép nhận một mã đã tồn tại.
- Người nhận không được để trống.
- Các mã sai trong lô phải giữ nguyên thứ tự ban đầu.

## 2. Luồng chương trình

**Bước 1: Khởi tạo**

- Gọi `make_parcels()` để tạo danh sách 3 đơn hàng mẫu.
- Hiển thị menu chính.

**Bước 2: Xử lý lựa chọn**

- Chọn 1: Hiển thị menu phụ.
  - Chọn 1: Nhập mã, gọi `clean()` để chuẩn hóa, kiểm tra định dạng và chữ số kiểm tra.
  - Chọn 2: Nhập 9 chữ số đầu, tính chữ số kiểm tra bằng Luhn và in mã đầy đủ.
- Chọn 2: Nhập mã và người nhận, kiểm tra định dạng, checksum, mã trùng và người nhận trước khi thêm đơn.
- Chọn 3: Nhập danh sách mã, tách mã, chuẩn hóa và gọi `invalid_codes()` để tìm mã sai.
- Chọn 4: Hiển thị danh sách đơn đã nhận.
- Chọn 5: Kết thúc chương trình.

**Bước 3: Xử lý lỗi**

- Nếu nhập sai lựa chọn, hiển thị thông báo phù hợp.
- Nếu mã không hợp lệ, thông báo lỗi và quay lại menu chính.
- Nếu chuỗi rỗng hoặc danh sách rỗng, xử lý an toàn.
- Chương trình không bị dừng đột ngột khi người dùng nhập dữ liệu sai.

**Mã giả:**

```text
BẮT ĐẦU
    parcels = make_parcels()

    LẶP menu chính
        Nhập lựa chọn

        NẾU lựa chọn = 1
            Hiển thị menu phụ
            Nhập lựa chọn phụ
            Kiểm tra mã hoặc tính checksum

        NẾU lựa chọn = 2
            Nhập mã vận đơn và người nhận
            Kiểm tra và nhận đơn

        NẾU lựa chọn = 3
            Nhập danh sách mã
            Tìm và hiển thị mã sai

        NẾU lựa chọn = 4
            Hiển thị đơn đã nhận

        NẾU lựa chọn = 5
            Thoát chương trình

        NGƯỢC LẠI
            Thông báo lựa chọn không hợp lệ
KẾT THÚC
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `clean(text)` | Chuỗi rỗng trả về `""`. | Xử lý ký tự đầu tiên, bỏ dấu cách và dấu gạch ngang, chuẩn hóa chữ thường thành chữ hoa rồi nối với kết quả `clean(text[1:])`. | Mỗi lần gọi làm chuỗi ngắn đi một ký tự cho đến khi chuỗi rỗng. |
| `luhn_sum(digits, double)` | Chuỗi rỗng trả về `0`. | Lấy chữ số cuối, nếu `double = True` thì nhân đôi và trừ 9 nếu kết quả lớn hơn 9. Cộng giá trị đó với lời gọi đệ quy trên phần còn lại và đảo trạng thái `double`. | Mỗi lần gọi loại bỏ một chữ số cho đến khi không còn chữ số. |
| `invalid_codes(codes)` | Danh sách rỗng trả về `[]`. | Kiểm tra mã đầu tiên. Nếu mã sai thì thêm vào kết quả, sau đó nối với kết quả xử lý phần danh sách còn lại. | Mỗi lần gọi bỏ đi một phần tử, đến khi danh sách rỗng. |

### Chạy tay `luhn_sum("8402193752", False)`

Thuật toán duyệt từ phải sang trái. `False` nghĩa là chữ số đầu tiên tính từ bên phải không gấp đôi.

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---:|---|---:|
| 1 | 2 | Không | 2 |
| 2 | 5 | Có | 10 - 9 = 1 |
| 3 | 7 | Không | 7 |
| 4 | 3 | Có | 6 |
| 5 | 9 | Không | 9 |
| 6 | 1 | Có | 2 |
| 7 | 2 | Không | 2 |
| 8 | 0 | Có | 0 |
| 9 | 4 | Không | 4 |
| 10 | 8 | Có | 16 - 9 = 7 |
| **Tổng** | | | **40** |

Kết quả:

```python
luhn_sum("8402193752", False) == 40
```

Vì `40 % 10 == 0` nên mã vận đơn hợp lệ.

## 4. Chi phí chép chuỗi khi cắt `text[1:]`

Trong Python, mỗi lần thực hiện `text[1:]` sẽ tạo một chuỗi mới và sao chép các ký tự còn lại.

Với chuỗi có độ dài `n`, số ký tự phải sao chép qua các lần gọi đệ quy là:

\[
(n-1)+(n-2)+...+1+0
\]

Tổng số ký tự được sao chép:

\[
S=\frac{n(n-1)}{2}
\]

Ví dụ, chuỗi có 5 ký tự:

- Lần 1: Sao chép 4 ký tự.
- Lần 2: Sao chép 3 ký tự.
- Lần 3: Sao chép 2 ký tự.
- Lần 4: Sao chép 1 ký tự.
- Lần 5: Sao chép 0 ký tự.

Tổng cộng: \(4+3+2+1=10\) ký tự.

**Độ phức tạp:**

- Thời gian: \(O(n^2)\), do tổng chi phí sao chép chuỗi tăng theo bình phương độ dài.
- Bộ nhớ: \(O(n^2)\) nếu tính tổng các chuỗi con được tạo ra; ngoài ra ngăn xếp đệ quy sử dụng \(O(n)\).

**Kết luận:** Sử dụng đệ quy giúp chương trình đáp ứng yêu cầu xử lý chuỗi và danh sách không dùng vòng lặp. Tuy nhiên, với chuỗi dài, thao tác cắt chuỗi tạo ra chi phí sao chép lớn. Với dữ liệu mã vận đơn chỉ có 10 chữ số, cách triển khai này vẫn phù hợp.
