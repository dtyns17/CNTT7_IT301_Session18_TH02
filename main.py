"""Chương trình menu dòng lệnh bảng giá khuyến mãi Co.opmart."""
from khuyen_mai import make_items, add_item, update_price, merge_sort_items, cheapest


def show_menu():
    """In menu chính."""
    print()
    print("===== CO.OPMART - KHUYẾN MÃI CUỐI TUẦN =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm sản phẩm")
    print("3. Đổi giá")
    print("4. Xem k sản phẩm rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """In danh sách sản phẩm theo số thứ tự."""
    for index, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ" % (index, name, price))


def main():
    """Chạy vòng lặp menu; lỗi thao tác chỉ được thông báo và không làm dừng chương trình."""
    items = make_items()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print(f"Đang có {len(items)} sản phẩm. Tạm biệt!")
            break
        if choice == "1":
            show_rows(merge_sort_items(items))
        elif choice == "2":
            try:
                name = input("Tên sản phẩm: ")
                price_text = input("Giá (đồng): ")
                added_name = add_item(items, name, price_text)
                print(f"Đã thêm {added_name}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Dữ liệu nhập không đầy đủ")
        elif choice == "3":
            try:
                name = input("Tên sản phẩm: ")
                price_text = input("Giá mới (đồng): ")
                item_name, old_price, new_price = update_price(items, name, price_text)
                print(f"Đã đổi giá {item_name}: {old_price} -> {new_price}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Dữ liệu nhập không đầy đủ")
        elif choice == "4":
            try:
                k_text = input("Nhập số sản phẩm muốn xem: ")
                show_rows(cheapest(items, k_text))
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Dữ liệu nhập không đầy đủ")
        elif choice == "5":
            print(f"Đang có {len(items)} sản phẩm. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
