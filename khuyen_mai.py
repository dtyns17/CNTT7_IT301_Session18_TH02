"""Nghiệp vụ bảng giá khuyến mãi Co.opmart."""


def make_items():
    """Có sẵn. Dữ liệu mẫu theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def check_price(text):
    """Kiểm tra và trả về giá nguyên hợp lệ; dữ liệu sai phát sinh ValueError."""
    try:
        price = int(text)
    except (TypeError, ValueError):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    if price < 1000 or price > 5000000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    return price


def find_index(items, name):
    """Tìm vị trí theo tên đã bỏ khoảng trắng hai đầu, không phân biệt hoa thường."""
    normalized_name = name.strip().casefold()
    for index, (item_name, _price) in enumerate(items):
        if item_name.strip().casefold() == normalized_name:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối danh sách và trả về tên đã chuẩn hóa khoảng trắng."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")
    price = check_price(price_text)
    if find_index(items, clean_name) != -1:
        raise ValueError(f"Sản phẩm đã có: {clean_name}")
    items.append((clean_name, price))
    return clean_name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm; trả về (tên gốc, giá cũ, giá mới)."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")
    index = find_index(items, clean_name)
    if index == -1:
        raise ValueError(f"Không có sản phẩm {clean_name}")
    new_price = check_price(price_text)
    old_name, old_price = items[index]
    items[index] = (old_name, new_price)
    return old_name, old_price, new_price


def comes_first(x, y):
    """So sánh theo giá tăng dần, sau đó tên không phân biệt hoa thường."""
    x_key = (x[1], x[0].strip().casefold())
    y_key = (y[1], y[0].strip().casefold())
    return x_key <= y_key


def merge_sort_items(items):
    """Merge sort đệ quy, trả list mới và không thay đổi list đầu vào."""
    if len(items) <= 1:
        return items[:]
    middle = len(items) // 2
    left = merge_sort_items(items[:middle])
    right = merge_sort_items(items[middle:])
    merged = []
    left_index = 0
    right_index = 0
    while left_index < len(left) and right_index < len(right):
        if comes_first(left[left_index], right[right_index]):
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def cheapest(items, k_text):
    """Trả về k sản phẩm rẻ nhất theo đúng thứ tự hiển thị."""
    try:
        k = int(k_text)
    except (TypeError, ValueError):
        raise ValueError(f"Số sản phẩm phải từ 1 đến {len(items)}")
    if k < 1 or k > len(items):
        raise ValueError(f"Số sản phẩm phải từ 1 đến {len(items)}")
    return merge_sort_items(items)[:k]
