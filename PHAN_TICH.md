# PHÂN TÍCH – Co.opmart Promo Board CLI

## 1. Mục tiêu và dữ liệu

Chương trình quản lý danh sách sản phẩm khuyến mãi, mỗi phần tử có dạng `(tên, giá)`. Dữ liệu mẫu gồm sáu sản phẩm theo thứ tự ngành hàng gửi lên. Khi hiển thị, chương trình sắp xếp theo khóa `(giá, tên.casefold())`: giá tăng dần; nếu giá bằng nhau thì tên tăng dần, không phân biệt hoa thường. Tên nhập vào được `strip()` để bỏ khoảng trắng ở hai đầu.

**Nguyên tắc quan trọng:** thao tác xem bảng và xem k sản phẩm rẻ nhất đều sắp xếp một danh sách mới. Danh sách gốc không bị thay đổi thứ tự. Thêm và đổi giá mới là các thao tác chủ động thay đổi dữ liệu gốc.

## 2. Input/Output từng chức năng

| Chức năng | Input | Output / thay đổi |
|---|---|---|
| 1. Xem bảng giá | Lựa chọn `1` | In toàn bộ sản phẩm theo giá tăng dần, cùng giá theo tên. Không sửa list gốc. |
| 2. Thêm sản phẩm | Tên và giá dạng chuỗi | Nếu hợp lệ, thêm `(tên đã strip, giá nguyên)` vào cuối list và in `Đã thêm <tên>`. |
| 3. Đổi giá | Tên và giá mới | Tìm tên không phân biệt hoa thường; đổi giá và in `Đã đổi giá <tên>: <cũ> -> <mới>`. |
| 4. Xem k rẻ nhất | k dạng chuỗi | Kiểm tra k trong `[1, số sản phẩm]`, in k dòng đầu của bản sắp xếp mới. |
| 5. Thoát | Lựa chọn `5` | In `Đang có <n> sản phẩm. Tạm biệt!` và kết thúc. |

### Các trường hợp lỗi và edge cases

- Tên rỗng hoặc chỉ có khoảng trắng: `Lỗi: Tên sản phẩm không được để trống`.
- Giá là chữ, chuỗi rỗng, số thập phân, số âm, nhỏ hơn 1000 hoặc lớn hơn 5000000: `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000`.
- Tên trùng, so sánh không phân biệt hoa thường: `Lỗi: Sản phẩm đã có: <tên nhập đã strip>`.
- Đổi giá tên không tồn tại: `Lỗi: Không có sản phẩm <tên nhập đã strip>`.
- k không phải số nguyên hoặc nằm ngoài `[1, n]`: `Lỗi: Số sản phẩm phải từ 1 đến <n>`.
- Lựa chọn menu khác 1–5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`
- Sau lỗi, vòng lặp menu tiếp tục; dữ liệu chỉ thay đổi khi thêm hoặc đổi giá thành công.
- Với list một phần tử, hàm Merge sort trả về `items[:]`, do đó bằng về nội dung nhưng khác đối tượng. Với list rỗng, trả về list rỗng mới.
- Hai sản phẩm cùng giá được so sánh tiếp theo tên. Ví dụ `Bánh quy` đứng trước `Nước mắm 500ml` ở giá 39000 đồng.

## 3. Luồng chương trình

1. Tạo dữ liệu gốc bằng `make_items()`.
2. In menu và đọc lựa chọn.
3. Nếu chọn 1: gọi `merge_sort_items(items)` rồi in kết quả.
4. Nếu chọn 2: đọc tên, giá; gọi `add_item`; bắt `ValueError` và in sau tiền tố `Lỗi:`.
5. Nếu chọn 3: đọc tên, giá mới; gọi `update_price`; in giá cũ và mới hoặc thông báo lỗi.
6. Nếu chọn 4: đọc k; gọi `cheapest`; in kết quả hoặc thông báo lỗi.
7. Nếu chọn 5: in số sản phẩm và thoát. Lựa chọn khác in thông báo không hợp lệ rồi quay lại bước 2.

## 4. Merge sort từng bước

### B1 – Trường hợp cơ sở

Nếu `len(items) <= 1`, trả về `items[:]`. Không còn gì để chia hoặc sắp xếp. Dùng slicing để bảo đảm kết quả là list mới, kể cả list một phần tử.

### B2 – Chia đôi

Tính `middle = len(items) // 2`. Tạo hai nửa `items[:middle]` và `items[middle:]`. Với số phần tử lẻ, nửa trái có ít phần tử hơn nửa phải một phần tử.

### B3 – Sắp xếp đệ quy

Gọi `merge_sort_items` cho nửa trái và nửa phải. Mỗi lời gọi tiếp tục chia cho đến khi gặp trường hợp cơ sở.

### B4 – Hai nửa đã có thứ tự

Sau khi hai lời gọi đệ quy trả về, `left` và `right` đều đã tăng dần theo khóa `(giá, tên.casefold())`.

### B5 – Trộn

Dùng hai chỉ số bắt đầu từ 0. So sánh phần tử đầu chưa lấy của hai nửa bằng `comes_first`; đưa phần tử đứng trước vào `merged`, tăng chỉ số tương ứng. Khi một nửa hết, nối phần còn lại của nửa kia. Không dùng `sort()` hoặc `sorted()`.

### Cây chia và trộn với sáu sản phẩm mẫu

Ký hiệu ngắn: `Sữa=32`, `Gạo=165`, `Nước=39`, `Dầu=52`, `Mì=105`, `Bánh=39` (đơn vị nghìn đồng).

```text
Chia:
[ Sữa32, Gạo165, Nước39, Dầu52, Mì105, Bánh39 ]
                    /                         \
       [ Sữa32, Gạo165, Nước39 ]       [ Dầu52, Mì105, Bánh39 ]
             /              \                 /             \
       [ Sữa32 ]       [ Gạo165, Nước39 ] [ Dầu52 ]    [ Mì105, Bánh39 ]
                           /      \                         /      \
                      [Gạo165] [Nước39]                [Mì105] [Bánh39]

Trộn từ dưới lên:
[Gạo165] + [Nước39]       -> [Nước39, Gạo165]
[Mì105] + [Bánh39]         -> [Bánh39, Mì105]
[Sữa32] + [Nước39,Gạo165]  -> [Sữa32, Nước39, Gạo165]
[Dầu52] + [Bánh39,Mì105]   -> [Bánh39, Dầu52, Mì105]
Hai nửa cuối cùng:
[Sữa32,Nước39,Gạo165] + [Bánh39,Dầu52,Mì105]
-> [Sữa32, Bánh39, Nước39, Dầu52, Mì105, Gạo165]
```

Ở hai phần tử cùng giá 39, phép so sánh tên đưa `Bánh quy` trước `Nước mắm 500ml`.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu merge_sort_items(items)]) --> B{len(items) <= 1?}
    B -- Có --> C[Trả về items[:] – bản sao]
    B -- Không --> D[Chia tại middle = len(items) // 2]
    D --> E[Gọi đệ quy sắp xếp nửa trái]
    E --> F[Gọi đệ quy sắp xếp nửa phải]
    F --> G[So sánh đầu hai nửa và trộn vào list mới]
    G --> H[Nối phần còn lại]
    H --> I([Trả về list đã sắp xếp])
    C --> J([Kết thúc])
    I --> J
```

## 5. Ba câu hỏi kiểm tra đệ quy

1. **Có điều kiện dừng không?** Có: `len(items) <= 1`. Khi list rỗng hoặc có một phần tử, hàm trả bản sao và không gọi tiếp.
2. **Mỗi lần gọi có tiến gần điều kiện dừng không?** Có: mỗi lời gọi làm việc trên hai lát cắt có kích thước nhỏ hơn list ban đầu khi `len(items) > 1`; kích thước giảm cho đến 0 hoặc 1.
3. **Có kết hợp kết quả các lời gọi đệ quy để giải bài toán ban đầu không?** Có: hai nửa được sắp xếp độc lập, sau đó trộn thành list hoàn chỉnh theo cùng khóa so sánh.

Nếu điều kiện cơ sở chỉ viết `len(items) == 1`, lời gọi với list rỗng sẽ không dừng tại đó. Vì `0 // 2 == 0`, hai lát cắt vẫn rỗng và hàm tiếp tục gọi chính nó vô hạn, cuối cùng gây `RecursionError`. Vì vậy dùng `len(items) <= 1`.

## 6. Độ phức tạp và lý do hiệu năng

- **Thời gian:** `O(n log n)` trong trường hợp tốt, trung bình và xấu. Ở mỗi mức đệ quy, tổng số phần tử được trộn là n; số mức chia xấp xỉ `log2(n)`.
- **Bộ nhớ phụ:** `O(n)` cho các list con và list kết quả ở các mức trộn (cộng thêm ngăn xếp đệ quy `O(log n)`).
- **Với 50.000 sản phẩm:** Merge sort thực hiện số lượng công việc tăng gần theo `n log2(n)`, khoảng 50.000 × 15,6 mức so sánh/di chuyển theo bậc độ lớn, nên phù hợp với bộ kiểm tra thời gian.
- **Selection sort:** mỗi vòng phải tìm phần tử nhỏ nhất trong phần chưa xếp; tổng số so sánh xấp xỉ `n(n-1)/2`, tức `O(n²)`. Với 50.000 phần tử là khoảng 1,25 tỷ lượt so sánh, lớn hơn rất nhiều so với Merge sort.

## 7. Phân chia module

- `khuyen_mai.py`: chỉ chứa hàm nghiệp vụ; không gọi `input()` hoặc `print()`.
- `main.py`: chịu trách nhiệm nhập/xuất, menu, bắt lỗi và hiển thị thông báo.
- `kiem_tra.py`: bộ kiểm tra do giảng viên cung cấp; không chỉnh sửa.
- `PHAN_TICH.md`: tài liệu phân tích, giả mã, lưu đồ, đệ quy và Big-O.
