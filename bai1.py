cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("Shoppe cart management system")
    print("""
1. Xem chi tiết giỏ hàng và tính tổng tiền
2. Thêm sản phẩm mới và cộng dồn số lượng
3. Cập nhật số lượng của 1 sản phẩm
4. Xóa sản phẩm ra khỏi giỏ hàng
5. Thoát!
    """
    )
    choice = input("Nhập vào lựa chọn của bạn: ")
    match choice:
        case "1":
            print("-- Chi tiết giỏ hảng -- ")
            print(f"STT | Mã SP | Tên sản phẩm   | SL | Đơn giá      | Thành tiền       |")
            print("---------------------------------------------------------------------------")
            for index, value in enumerate(cart_items , start=0):
                print(f"{index + 1} | {cart_items[index][0]} | {cart_items[index][1]}        | {cart_items[index][2]} | {cart_items[index][3]}      | {cart_items[index][2] * cart_items[index][3]}       |")
                
        case "2":
            new_product_id = input("Mã sản phẩm:")
            product_name = input("Tên sản phẩm mới: ")
            product_quantity = int(input("Nhập số lượng: "))
            product_price = float(input("Nhập giá sản phẩm: "))
            flag = False

            for i in range(len(cart_items)):
                if (cart_items[i][0] == new_product_id):
                    print("Mã sản phẩm này đã tồn tại, tiến hành cập nhật!")
                    cart_items[i][2] += product_quantity
                    flag = True
                    break
                if (flag == False):
                    cart_items.append([new_product_id, product_name, product_quantity, product_price])   

                
        case "3":
            product_id = input("Mã sản phẩm mới:")
            new_product_quantity = int(input("Nhập số lượng: "))
            flag = False
            for i in range(len(cart_items)):
                if (cart_items[i][0] == product_id):
                    cart_items[i][2] = new_product_quantity
                    print("Đã tìm thấy, tiến hành cập nhật!")
                    flag = True
                    break
                if (flag == False):
                    print("Không tìm thấy!!!")
        case "4":
            print()
        case "5":
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")
          