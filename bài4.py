product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for i in range(len(product_list)):
                product = product_list[i]

                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{i + 1}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Trạng thái: {status}"
                )

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                found = True

                quantity_buy = input("Nhập số lượng khách mua: ")

                if not quantity_buy.isdigit() or int(quantity_buy) <= 0:
                    print("Số lượng mua không hợp lệ")
                    break

                quantity_buy = int(quantity_buy)

                if quantity_buy > product["quantity"]:
                    print("Số lượng trong kho không đủ để bán")
                    break

                product["quantity"] -= quantity_buy
                product["sold"] += quantity_buy

                total_money = quantity_buy * product["price"]

                print("Bán hàng thành công")
                print("Khách cần thanh toán:", total_money)
                break

        if not found:
            print("Không tìm thấy sản phẩm cần bán")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                found = True

                quantity_add = input("Nhập số lượng nhập thêm: ")

                if not quantity_add.isdigit() or int(quantity_add) <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                    break

                product["quantity"] += int(quantity_add)

                print("Nhập kho thành công")
                break

        if not found:
            print("Không tìm thấy sản phẩm cần nhập kho")

    elif choice == "4":
        print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

        total_revenue = 0
        best_seller = ""
        max_sold = 0

        for i in range(len(product_list)):
            product = product_list[i]
            revenue = product["price"] * product["sold"]

            total_revenue += revenue

            print(
                f"{i + 1}. {product['product_name']} | "
                f"Đã bán: {product['sold']} | "
                f"Doanh thu: {revenue}"
            )

            if product["sold"] > max_sold:
                max_sold = product["sold"]
                best_seller = product["product_name"]

        if total_revenue == 0:
            print("Chưa có doanh thu phát sinh.")
        else:
            print("\nTổng doanh thu:", total_revenue)
            print("Sản phẩm bán chạy nhất:", best_seller)

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

# Chương trình sử dụng list chứa các dictionary để lưu nhiều sản phẩm.
# Mã sản phẩm luôn được chuẩn hóa bằng strip() và upper() trước khi tìm kiếm.
# Khi bán hàng sẽ kiểm tra tồn kho, sau đó giảm quantity và tăng sold.
# Khi nhập kho sẽ cộng thêm vào số lượng hiện có.
# Báo cáo doanh thu được tính bằng giá bán nhân số lượng đã bán,
# đồng thời tìm sản phẩm có số lượng bán cao nhất để xác định sản phẩm bán chạy.