import re

def normalize_shop_name(name: str) -> str:
    """
    Chuẩn hóa tên shop:
    - Loại bỏ khoảng trắng đầu và cuối
    - Chuyển toàn bộ thành chữ thường
    - Thay khoảng trắng giữa các từ bằng dấu gạch ngang '-'
    - Thêm tiền tố 'shop-' nếu chưa có
    """
    name = name.strip()
    name = name.lower()
    # Thay nhiều khoảng trắng liên tiếp bằng một dấu gạch ngang
    name = re.sub(r'\s+', '-', name)
    if not name.startswith('shop-'):
        name = 'shop-' + name
    return name


def capitalize_words(text: str) -> str:
    """Viết hoa chữ cái đầu mỗi từ (Title Case)."""
    return ' '.join(word.capitalize() for word in text.split())


def process_product(shop_name: str, product_name: str, description: str,
                    category: str, keywords: str) -> dict:
    """
    Xử lý và chuẩn hóa dữ liệu sản phẩm, trả về dict kết quả gồm:
    - Tên shop sau chuẩn hóa
    - Tên sản phẩm sau chuẩn hóa (Title Case, bỏ khoảng trắng đầu/cuối)
    - Mô tả đã bỏ khoảng trắng đầu/cuối
    - Độ dài mô tả
    - Danh mục chuẩn hóa (chữ thường)
    - Danh sách từ khóa đã bỏ khoảng trắng
    - Số lượng từ khóa
    - Mô tả toàn bộ chữ thường / chữ hoa
    """
    clean_shop = shop_name.strip()
    clean_name = capitalize_words(product_name.strip())
    clean_desc = description.strip()
    clean_category = category.strip().lower()

    # Tách từ khóa theo dấu phẩy và chuẩn hóa khoảng trắng
    raw_keywords = [kw.strip() for kw in keywords.split(',') if kw.strip()]

    return {
        'shop_name': clean_shop,
        'product_name': clean_name,
        'description': clean_desc,
        'desc_length': len(clean_desc),
        'category': clean_category,
        'keywords': raw_keywords,
        'keyword_count': len(raw_keywords),
        'desc_lower': clean_desc.lower(),
        'desc_upper': clean_desc.upper(),
    }


def validate_discount_code(code: str) -> tuple[bool, str]:
    """
    Kiểm tra mã giảm giá theo 5 quy tắc:
    1. Không được rỗng
    2. Không chứa khoảng trắng
    3. Độ dài từ 6 đến 12 ký tự
    4. Phải viết hoa toàn bộ
    5. Chỉ chứa chữ cái và chữ số, bắt đầu bằng 'SALE'
    Trả về (True, '') nếu hợp lệ, (False, lý do) nếu không hợp lệ.
    """
    if not code:
        return False, "Mã giảm giá không được rỗng"
    if ' ' in code:
        return False, "Mã giảm giá không được chứa khoảng trắng"
    if not (6 <= len(code) <= 12):
        return False, "Mã giảm giá phải có độ dài từ 6 đến 12 ký tự"
    if code != code.upper():
        return False, "Mã giảm giá phải được viết hoa toàn bộ"
    if not code.isalnum():
        return False, "Mã giảm giá chỉ được chứa chữ cái và chữ số"
    if not code.startswith('SALE'):
        return False, "Mã giảm giá phải bắt đầu bằng chuỗi SALE"
    return True, ""


def replace_keyword_in_desc(description: str, old_kw: str, new_kw: str) -> tuple[str, int]:
    """
    Tìm và thay thế từ khóa trong mô tả sản phẩm.
    Trả về (mô tả mới, số lần xuất hiện của từ khóa cần tìm).
    Nếu từ khóa không tồn tại, trả về mô tả gốc và count = 0.
    """
    count = description.count(old_kw)
    if count == 0:
        return description, 0
    new_desc = description.replace(old_kw, new_kw)
    return new_desc, count


def print_menu():
    print("\n" + "=" * 50)
    print("|  HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE  |")
    print("=" * 50)
    print("|  1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê  |")
    print("|  2. Chuẩn hóa tên shop                              |")
    print("|  3. Kiểm tra mã giảm giá hợp lệ                     |")
    print("|  4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm|")
    print("|  5. Thoát chương trình                              |")
    print("=" * 50)


def get_menu_choice() -> int:
    while True:
        raw = input("> Mời bạn chọn chức năng (1-5): ").strip()
        # Edge case: không phải số nguyên
        try:
            choice = int(raw)
        except ValueError:
            print("Lựa chọn không hợp lệ. Vui lòng nhập một số nguyên từ 1 đến 5.")
            continue
        # Edge case: số ngoài khoảng cho phép
        if not (1 <= choice <= 5):
            print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
            continue
        return choice


def feature_1_product_input():
    """
    Chức năng 1: Nhập dữ liệu sản phẩm và xem báo cáo thống kê.
    Xử lý edge case: tên shop rỗng, mô tả rỗng.
    """
    print("\n--- CHỨC NĂNG 1: Nhập dữ liệu sản phẩm ---")

    # Edge case: tên shop rỗng hoặc chỉ khoảng trắng
    shop_name = input("Tên shop: ")
    if not shop_name.strip():
        print("Tên shop không được bỏ trống")
        return

    product_name = input("Tên sản phẩm: ")
    description = input("Mô tả sản phẩm: ")

    # Edge case: mô tả rỗng hoặc chỉ khoảng trắng
    if not description.strip():
        print("Mô tả sản phẩm không được rỗng")
        return

    category = input("Danh mục sản phẩm: ")
    keywords = input("Danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")

    result = process_product(shop_name, product_name, description, category, keywords)

    print("\n--- KẾT QUẢ ---")
    print(f"Tên shop sau khi loại bỏ khoảng trắng đầu và cuối: {result['shop_name']}")
    print(f"Tên sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ: {result['product_name']}")
    print(f"Mô tả sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối: {result['description']}")
    print(f"Độ dài mô tả sản phẩm: {result['desc_length']}")
    print(f"Danh mục sản phẩm sau khi chuẩn hóa khoảng trắng, chuyển hóa thành chữ thường: {result['category']}")
    print(f"Danh sách từ khóa sau khi chuẩn hóa khoảng trắng: {result['keywords']}")
    print(f"Số lượng từ khóa tìm kiếm: {result['keyword_count']}")
    print(f"Mô tả sản phẩm được chuyển toàn bộ sang chữ thường: {result['desc_lower']}")
    print(f"Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa: {result['desc_upper']}")


def feature_2_normalize_shop():
    """
    Chức năng 2: Chuẩn hóa tên shop theo định dạng slug có tiền tố 'shop-'.
    """
    print("\n--- CHỨC NĂNG 2: Chuẩn hóa tên Shop ---")
    shop_name = input("Tên shop ban đầu: ")
    normalized = normalize_shop_name(shop_name)
    print(f"Tên shop sau khi được chuẩn hóa: {normalized}")


def feature_3_validate_discount():
    """
    Chức năng 3: Kiểm tra mã giảm giá hợp lệ theo 5 quy tắc.
    Hiển thị danh sách hashtag hiện tại nếu hợp lệ.
    """
    print("\n--- CHỨC NĂNG 3: Kiểm tra mã giảm giá hợp lệ ---")

    # Danh sách hashtag giả lập (trong thực tế có thể lấy từ database)
    hashtag_list = ["#SALE2024", "#SALEGAME50", "#SALESUMMER"]

    code = input("Nhập mã giảm giá: ")
    is_valid, reason = validate_discount_code(code)

    if is_valid:
        print("Mã giảm giá hợp lệ")
        print(f"Danh sách Hashtag hiện tại: {', '.join(hashtag_list)}")
        # Thêm hashtag mới dựa trên mã vừa nhập
        new_hashtag = '#' + code
        hashtag_list.append(new_hashtag)
        print(f"Đã thêm #{code} vào danh sách. Danh sách mới: {', '.join(hashtag_list)}")
    else:
        print(f"Mã giảm giá không hợp lệ. Lý do: {reason}")


def feature_4_replace_keyword():
    """
    Chức năng 4: Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm.
    Hiển thị số lần xuất hiện và mô tả sau khi thay thế.
    """
    print("\n--- CHỨC NĂNG 4: Tìm kiếm và thay thế từ khóa trong mô tả ---")
    description = input("Mô tả sản phẩm hiện tại: ")
    old_kw = input("Từ khóa cần tìm: ")
    new_kw = input("Từ khóa thay thế: ")

    new_desc, count = replace_keyword_in_desc(description, old_kw, new_kw)

    if count == 0:
        print(f"Không tìm thấy từ khóa '{old_kw}' trong mô tả sản phẩm.")
    else:
        print(f"Số lần xuất hiện của từ khóa: {count}")
        print(f"Mô tả sau khi thay thế: {new_desc}")


def main():
    while True:
        print_menu()
        choice = get_menu_choice()

        if choice == 1:
            feature_1_product_input()
        elif choice == 2:
            feature_2_normalize_shop()
        elif choice == 3:
            feature_3_validate_discount()
        elif choice == 4:
            feature_4_replace_keyword()
        elif choice == 5:
            print("Thoát chương trình")
            break


if __name__ == "__main__":
    main()