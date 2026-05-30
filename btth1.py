cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("""
                SHOPEE CART MANAGEMENT SYSTEM 

                1. Xem chi tiết giỏ hàng & Tính tổng tiền
                2. Thêm sản phẩm mới / Cộng dồn số lượng
                3. Cập nhật số lượng của một sản phẩm
                4. Xóa sản phẩm khỏi giỏ hàng
                5. Thoát chương trình

""")

    choose = input("Mời bạn nhập chức năng: ")

    match choose:

        # Chức năng 1
        case "1":
            total_money = 0
            quantity_money = 0

            print("\nCHI TIET GIO HANG")
            print("STT | MA SP | TEN SAN PHAM | SO LUONG | DON GIA | THANH TIEN")

            for index, item in enumerate(cart_items, start=1):
                thanh_tien = item[2] * item[3]

                print(
                    f"{index} | {item[0]} | {item[1]} | "
                    f"{item[2]} | {item[3]} | {thanh_tien}"
                )

                total_money += thanh_tien
                quantity_money += item[2]

            print(f"Tong so luong san pham: {quantity_money}")
            print(f"Tong tien: {total_money}")

        # Chức năng 2
        case "2":
            new_id = input("Nhap ma san pham: ")

            flag = False

            for item in cart_items:
                if new_id == item[0]:

                    add_quantity = int(input("Nhap so luong can them: "))

                    if add_quantity <= 0:
                        print("So luong phai lon hon 0")
                        flag = True
                        break

                    item[2] += add_quantity

                    print("Da cong don so luong thanh cong")
                    flag = True
                    break

            if not flag:

                name_product = input("Nhap ten san pham: ")

                new_quantity = int(input("Nhap so luong: "))
                new_price = int(input("Nhap don gia: "))

                if new_quantity <= 0 or new_price <= 0:
                    print("So luong va don gia phai lon hon 0")
                else:
                    cart_items.append(
                        [new_id, name_product, new_quantity, new_price]
                    )
                    print("Them san pham thanh cong")

        # Chức năng 3
        case "3":
            update_id = input("Nhap ma san pham can cap nhat: ")

            found = False

            for item in cart_items:

                if update_id == item[0]:

                    new_quantity = int(input("Nhap so luong moi: "))

                    if new_quantity <= 0:
                        print("So luong phai lon hon 0")
                    else:
                        item[2] = new_quantity
                        print("Cap nhat thanh cong")

                    found = True
                    break

            if not found:
                print("Ma san pham khong ton tai trong gio hang")
        case "4":
            delete_id = input("Nhap ma san pham can xoa: ")

            found = False

            for item in cart_items:

                if delete_id == item[0]:
                    cart_items.remove(item)
                    print("Xoa san pham thanh cong")
                    found = True
                    break

            if not found:
                print("Ma san pham khong ton tai trong gio hang")
        case "5":
            print("Cam on ban da su dung chuong trinh")
            break
        case _:
            print("Vui long nhap tu 1 den 5")