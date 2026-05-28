order_list = ["GE001", "GE002", "GE003"]

while True:
    choice = int(input("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình                  
"""))
    match choice:
        case 1:
            if not order_list:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for i, order in enumerate(order_list, start=1):
                    print(f"{i}. {order}")

        case 2:
            order_new = input("Nhập mã đơn hàng mới: ").strip().upper()
            order_list.append(order_new)
            print(f"Đã thêm đơn hàng {order_new} vào danh sách.")

        case 3:
            delelte_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
            if delelte_order in order_list:
                order_list.remove(delelte_order)
                print(f"Đã xóa đơn hàng {delelte_order}.")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")

        case 4:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

