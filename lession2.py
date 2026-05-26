# =========================================
# HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE
# =========================================

shop_name = ""
product_name = ""
description = ""
category = ""

keyword_list = []
coupon_list = []

while True:

    print("""
+======================================================+
|      HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE       |
+======================================================+
| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê     |
| 2. Chuẩn hóa tên shop                                |
| 3. Kiểm tra mã giảm giá hợp lệ                       |
| 4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm |
| 5. Thoát chương trình                                |
+======================================================+
""")

    choice = int(input("Mời bạn chọn chức năng (1-5): "))

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    match choice:
        case 1:
            print(" NHẬP THÔNG TIN SẢN PHẨM ")

            shop_name = input("Nhập tên shop: ").strip()

            if shop_name == "":
                print("Tên shop không được bỏ trống\n")
                continue

            product_name = input("Nhập tên sản phẩm: ").strip()
            description = input("Nhập mô tả sản phẩm: ").strip()

            if description == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            category = input("Nhập danh mục sản phẩm: ").strip()
            keywords = input("Nhập danh sách từ khóa (cách nhau bằng dấu phẩy): ")

            clean_product_name = product_name.title()
            clean_category = category.lower()
            description_length = len(description)
            keyword_list = []
            keyword_items = keywords.split(",")

            for item in keyword_items:
                item = item.strip()
                if item != "":
                    keyword_list.append(item)
            keyword_count = len(keyword_list)

            print(" BÁO CÁO THỐNG KÊ")
            print(f"Tên shop: {shop_name}")
            print(f"Tên sản phẩm: {clean_product_name}")
            print(f"Mô tả sản phẩm: {description}")
            print(f"Độ dài mô tả: {description_length}")
            print(f"Danh mục sản phẩm: {clean_category}")
            print(f"Danh sách từ khóa: {keyword_list}")
            print(f"Số lượng từ khóa: {keyword_count}")
            print(f"Mô tả chữ thường: {description.lower()}")
            print(f"Mô tả chữ hoa: {description.upper()}")
            print()

        case 2:
            print("CHUẨN HÓA TÊN SHOP ")
            raw_shop = input("Nhập tên shop: ").strip()

            if raw_shop == "":
                print("Tên shop không được bỏ trống\n")
                continue

            normalized_shop = raw_shop.lower()
            normalized_shop = normalized_shop.replace(" ", "-")

            if not normalized_shop.startswith("shop-"):
                normalized_shop = "shop-" + normalized_shop

            print(f"Tên shop ban đầu: {raw_shop}")
            print(f"Tên shop chuẩn hóa: {normalized_shop}\n")

        case 3:
            print(" KIỂM TRA MÃ GIẢM GIÁ ")

            coupon = input("Nhập mã giảm giá: ").strip()
            # Kiểm tra rỗng
            if coupon == "":
                print("Mã giảm giá không được rỗng")

            # Kiểm tra khoảng trắng
            elif " " in coupon:
                print("Mã giảm giá không được chứa khoảng trắng")

            # Kiểm tra độ dài
            elif len(coupon) < 6 or len(coupon) > 12:
                print("Mã giảm giá phải từ 6 đến 12 ký tự")

            # Kiểm tra viết hoa
            elif not coupon.upper():
                print("Mã giảm giá phải viết hoa toàn bộ")

            elif not coupon.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số\n")

            elif not coupon.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE\n")

            else:
                print("Mã giảm giá hợp lệ")
                coupon_list.append(coupon)
                print(f"Danh sách mã giảm giá: {coupon_list}")


        case 4:
            print("TÌM KIẾM VÀ THAY THẾ")

            if description == "":
                print("Chưa có mô tả sản phẩm")
                continue

            find_word = input("Nhập từ khóa cần tìm: ").strip()
            replace_word = input("Nhập từ khóa thay thế: ").strip()

            if find_word.lower() in description.lower():
                count_word = description.lower().count(find_word.lower())

                new_description = description.replace(find_word, replace_word)
                print(f"Số lần xuất hiện của từ khóa: {count_word}")
                print("Mô tả sau khi thay thế:")
                print(new_description)
                print()

            else:
                print("Không tìm thấy từ khóa trong mô tả sản phẩm")
        case 5:
            print("Thoát chương trình")
            break