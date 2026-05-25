shop_name = ""
product_title = ""
description_product = ""
category_product = ""
keyword_list = []
voucher_list = [] 

while True:
    try:
        choice_input = input("""
+================================================+
|       HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPE |
+================================================+
|  1. Nhập dữ liệu sản phẩm và xem báo cáo      |
|  2. Chuẩn hóa tên shop                         |
|  3. Kiểm tra mã giảm giá hợp lệ               |
|  4. Tìm kiếm và thay thế từ khóa trong mô tả   |
|  5. Thoát chương trình                         |
+================================================+
> Mời bạn chọn chức năng (1-5): """).strip()

        if not choice_input.isdigit():
            print("\n[LỖI] Lựa chọn không hợp lệ! Vui lòng nhập một số nguyên từ 1 đến 5.")
            continue
            
        choice = int(choice_input)

        if choice < 1 or choice > 5:
            print("\n[LỖI] Menu không có chức năng này! Vui lòng chọn lại từ 1 đến 5.")
            continue
        
        match choice:
            case 1:
                while True:
                    print("\n--- NHẬP DỮ LIỆU SẢN PHẨM ---")
                    temp_shop = input("Nhập tên shop: ").strip()
                    temp_title = input("Nhập tên sản phẩm: ").strip()
                    temp_description = input("Nhập mô tả sản phẩm: ").strip()
                    temp_category = input("Nhập danh mục sản phẩm: ").strip()
                    temp_keyword_raw = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ").strip()

                    if temp_shop == "":
                        print("[LỖI] Tên shop không được rỗng! Vui lòng nhập lại.")
                        continue
                    
                    if temp_description == "":
                        print("[LỖI] Mô tả sản phẩm không được rỗng! Vui lòng nhập lại.")
                        continue

                    # Lưu dữ liệu vào hệ thống khi hợp lệ
                    shop_name = temp_shop
                    product_title = temp_title.title()
                    description_product = temp_description
                    category_product = temp_category.lower() 
                    
                    if temp_keyword_raw:
                        keyword_list = [k.strip() for k in temp_keyword_raw.split(",") if k.strip() != ""]
                    else:
                        keyword_list = []
                        
                    print("\n=> Dữ liệu sản phẩm hợp lệ và đã được lưu vào hệ thống!")
                    break
                
                len_description = len(description_product)
                number_keyword = len(keyword_list)
                lower_description = description_product.lower()
                upper_description = description_product.upper()
                
                print("\n" + "="*20 + " BÁO CÁO THỐNG KÊ SẢN PHẨM " + "="*20)
                print(f"- Tên shop (loại bỏ khoảng trắng đầu cuối): {shop_name}")
                print(f"- Tên sản phẩm (Chuẩn hóa Title):           {product_title}")
                print(f"- Mô tả sản phẩm gốc:                       {description_product}")
                print(f"- Độ dài mô tả sản phẩm:                    {len_description} ký tự")
                print(f"- Danh mục sản phẩm (Chữ thường):           {category_product}")
                print(f"- Danh sách từ khóa tìm kiếm:               {', '.join(keyword_list)}")
                print(f"- Số lượng từ khóa tìm kiếm:                {number_keyword}")
                print(f"- Mô tả dạng chữ thường:                    {lower_description}")
                print(f"- Mô tả dạng chữ hoa:                       {upper_description}")
                print("="*67 + "\n")

            case 2:
                if shop_name == "":
                    print("\n[CẢNH BÁO] Hệ thống chưa có dữ liệu sản phẩm. Vui lòng chọn Chức năng 1 trước.")
                    continue
                
                print("\n--- CHUẨN HÓA TÊN SHOP ---")
                words = shop_name.lower().split()
                normalized_words = "-".join(words)
            
                if not normalized_words.startswith("shop-"):
                    normalized_shop = f"shop-{normalized_words}"
                else:
                    normalized_shop = normalized_words
                    
                print(f"Tên shop ban đầu:  \"{shop_name}\"")
                print(f"Tên shop chuẩn hóa: \"{normalized_shop}\"\n")

            case 3:
                print("\n--- KIỂM TRA MÃ GIẢM GIÁ HỢP LỆ ---")
                voucher_code = input("Nhập mã giảm giá cần kiểm tra: ").strip()
                
                if voucher_code == "":
                    print("-> Kết quả không hợp lệ: Mã giảm giá không được rỗng!")
                elif " " in voucher_code:
                    print("-> Kết quả không hợp lệ: Mã giảm giá không được chứa khoảng trắng!")
                elif not (6 <= len(voucher_code) <= 12):
                    print("-> Kết quả không hợp lệ: Mã giảm giá phải có độ dài từ 6 đến 12 ký tự!")
                elif not voucher_code.isupper():
                    print("-> Kết quả không hợp lệ: Mã giảm giá phải được viết hoa toàn bộ!")
                elif not voucher_code.isalnum():
                    print("-> Kết quả không hợp lệ: Mã giảm giá chỉ được chứa chữ cái và chữ số!")
                elif not voucher_code.startswith("SALE"):
                    print("-> Kết quả không hợp lệ: Mã giảm giá phải bắt đầu bằng chuỗi SALE!")
                else:
                    print("-> Mã giảm giá hợp lệ")
                    voucher_list.append(voucher_code)
                    print(f"Danh sách mã giảm giá hiện tại: {', '.join(voucher_list)}\n")

            case 4:
                if description_product == "":
                    print("\n[CẢNH BÁO] Hệ thống chưa có dữ liệu mô tả sản phẩm. Vui lòng chọn Chức năng 1 trước.")
                    continue
                
                print("\n--- TÌM KIẾM VÀ THAY THẾ TỪ KHÓA TRONG MÔ TẢ ---")
                search_keyword = input("Nhập từ khóa cần tìm: ")
                replace_keyword = input("Nhập từ khóa thay thế: ")
                
                if search_keyword in description_product:
                    count_appear = description_product.count(search_keyword)
                    new_description = description_product.replace(search_keyword, replace_keyword)
                    
                    print(f"\nSố lần xuất hiện của từ khóa: {count_appear}")
                    print(f"Mô tả sau khi thay thế:\n{new_description}")
                    description_product = new_description
                else:
                    print(f"\n[THÔNG BÁO] Không tìm thấy từ khóa '{search_keyword}' trong mô tả sản phẩm.")
                print()

            case 5:
                print("\nThoát chương trình. Tạm biệt!")
                break
                
    except Exception as e:
        print(f"\n[HỆ THỐNG] Lựa chọn không hợp lệ hoặc lỗi: {e}. Vui lòng nhập đúng yêu cầu!")