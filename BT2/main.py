shop_name = ""
product_name = ""
product_description = ""
category_name = ""
keyword_list = []
coupon_list = []

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")
    
    choice_input = input("Mời bạn chọn chức năng (1-5): ").strip()
    
    if not choice_input.isdigit():
        print("Lựa chọn không hợp lệ! Vui lòng nhập một số nguyên từ 1 đến 5.")
        continue
        
    choice = int(choice_input)
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ! Vui lòng chọn trong khoảng từ 1 đến 5.")
        continue
        
    if choice == "1":
        input_shop = input("Nhập tên shop: ")
        if not input_shop.strip():
            print("Tên shop không được bỏ trống")
            continue
            
        input_product = input("Nhập tên sản phẩm: ")
        
        input_description = input("Nhập mô tả sản phẩm: ")
        if not input_description.strip():
            print("Mô tả sản phẩm không được rỗng")
            continue
            
        input_category = input("Nhập danh mục sản phẩm: ")
        input_keywords = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")
        
        shop_name = input_shop.strip()
        product_name = input_product.strip()
        product_description = input_description.strip()
        category_name = " ".join(input_category.strip().split())
        
        keyword_list = []
        if input_keywords.strip():
            raw_keywords = input_keywords.split(",")
            for kw in raw_keywords:
                cleaned_kw = " ".join(kw.strip().split())
                if cleaned_kw:
                    keyword_list.append(cleaned_kw)
                    
        print("\n--- BÁO CÁO THỐNG KÊ SẢN PHẨM ---")
        print(f"Tên shop loại bỏ khoảng trắng đầu cuối: {shop_name}")
        print(f"Tên sản phẩm chuẩn hóa viết hoa đầu từ: {product_name.title()}")
        print(f"Mô tả sản phẩm loại bỏ khoảng trắng đầu cuối: {product_description}")
        print(f"Độ dài mô tả sản phẩm: {len(product_description)}")
        print(f"Danh mục sản phẩm chuẩn hóa chữ thường: {category_name.lower()}")
        print(f"Danh sách từ khóa đã chuẩn hóa: {keyword_list}")
        print(f"Số lượng từ khóa tìm kiếm: {len(keyword_list)}")
        print(f"Mô tả sản phẩm viết thường hoàn toàn: {product_description.lower()}")
        print(f"Mô tả sản phẩm viết hoa hoàn toàn: {product_description.upper()}")
        print("---------------------------------")
        
    elif choice == "2":
        if not shop_name:
            print("Vui lòng nhập dữ liệu hệ thống ở chức năng 1 trước!")
            continue
            
        processed_shop = " ".join(shop_name.split()).lower()
        processed_shop = processed_shop.replace(" ", "-")
        
        if not processed_shop.startswith("shop-"):
            processed_shop = "shop-" + processed_shop
            
        print(f"Tên shop ban đầu: \"{shop_name}\"")
        print(f"Tên shop sau khi được chuẩn hóa: \"{processed_shop}\"")
        
    elif choice == "3":
        coupon_code = input("Nhập mã giảm giá cần kiểm tra: ")
        
        if not coupon_code:
            print("Lỗi: Mã giảm giá không được rỗng")
        elif " " in coupon_code:
            print("Lỗi: Mã giảm giá không được chứa khoảng trắng")
        elif len(coupon_code) < 6 or len(coupon_code) > 12:
            print("Lỗi: Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
        elif not coupon_code.isupper():
            print("Lỗi: Mã giảm giá phải được viết hoa toàn bộ")
        elif not coupon_code.isalnum():
            print("Lỗi: Mã giảm giá chỉ được chứa chữ cái và chữ số")
        elif not coupon_code.startswith("SALE"):
            print("Lỗi: Mã giảm giá phải bắt đầu bằng chuỗi SALE")
        else:
            print("Mã giảm giá hợp lệ")
            coupon_list.append(coupon_code)
            print(f"Danh sách mã giảm giá hiện tại: {coupon_list}")
            
    elif choice == "4":
        if not product_description:
            print("Vui lòng nhập dữ liệu hệ thống ở chức năng 1 trước!")
            continue
            
        search_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ khóa thay thế: ")
        
        if search_keyword in product_description:
            occurrence_count = product_description.count(search_keyword)
            product_description = product_description.replace(search_keyword, replace_keyword)
            print(f"Số lần xuất hiện của từ khóa: {occurrence_count}")
            print(f"Mô tả sau khi thay thế:\n{product_description}")
        else:
            print("Không tìm thấy từ khóa cần tìm trong mô tả sản phẩm.")
            
    elif choice == "5":
        print("Thoát chương trình")
        break