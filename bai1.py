cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:
    print("\n===== AMAZON CART MANAGEMENT =====")
    print("1. Xem giỏ hàng")
    print("2. Thêm sản phẩm")
    print("3. Cập nhật số lượng")
    print("4. Xóa sản phẩm")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":

        if len(cart_items) == 0:
            print("Giỏ hàng đang trống.")
        else:
            total_quantity = 0
            total_money = 0

            print("\nDANH SÁCH SẢN PHẨM")

            for item in cart_items:
                item_total = item["number"] * item["price"]

                total_quantity += item["number"]
                total_money += item_total

                print(
                    f"Mã: {item['id']} | "
                    f"Tên: {item['name']} | "
                    f"SL: {item['number']} | "
                    f"Đơn giá: {item['price']:,} | "
                    f"Thành tiền: {item_total:,}"
                )

            print("\nTổng số lượng:", total_quantity)
            print("Tổng tiền:", format(total_money, ","))

    elif choice == "2":

        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        product_name = input("Nhập tên sản phẩm: ").strip()

        quantity = input("Nhập số lượng: ").strip()
        price = input("Nhập đơn giá: ").strip()

        if (
            not quantity.isdigit()
            or not price.isdigit()
            or int(quantity) <= 0
            or int(price) < 0
        ):
            print("Dữ liệu không hợp lệ.")
        else:
            quantity = int(quantity)
            price = int(price)

            found = False

            for item in cart_items:
                if item["id"] == product_id:
                    item["number"] += quantity
                    found = True

                    print("Đã cộng dồn số lượng sản phẩm.")
                    break

            if found:
                cart_items.append(
                    {
                        "id": product_id,
                        "name": product_name,
                        "number": quantity,
                        "price": price
                    }
                )

                print("Đã thêm sản phẩm mới.")

    elif choice == "3":

        product_id = input(
            "Nhập mã sản phẩm cần cập nhật: "
        ).strip().upper()

        new_quantity = input(
            "Nhập số lượng mới: "
        ).strip()

        if not new_quantity.isdigit() or int(new_quantity) <= 0:
            print("Số lượng không hợp lệ.")
        else:
            new_quantity = int(new_quantity)

            found = False

            for item in cart_items:
                if item["id"] == product_id:
                    item["number"] = new_quantity
                    found = True

                    print("Cập nhật thành công.")
                    break

            if found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "4":

        product_id = input(
            "Nhập mã sản phẩm cần xóa: "
        ).strip().upper()

        found = False

        for i in range(len(cart_items)):
            if cart_items[i]["id"] == product_id:
                cart_items.pop(i)
                found = True

                print("Xóa sản phẩm thành công.")
                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")