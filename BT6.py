# Dữ liệu gốc theo yêu cầu đề bài
raw_input = "   nGuyen vaN aN  ;  2004   "
current_year = 2026

while True:
    # Hiển thị Menu
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    # Nhận và làm sạch thao tác nhập của người dùng
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if choice == '1':
        print("\n--- DỮ LIỆU GỐC ---")
        # Dấu nháy đơn giúp nhìn rõ các khoảng trắng thừa
        print(f"'{raw_input}'")

    elif choice == '2':
        # Tách chuỗi bằng dấu chấm phẩy
        parts = raw_input.split(';')

        # Chuẩn hóa họ tên
        full_name = parts[0].strip().title()

        # Tính toán tuổi
        birth_year = int(parts[1].strip())
        age = current_year - birth_year

        print("\n--- KẾT QUẢ CHUẨN HÓA ---")
        print(f"Họ và tên : {full_name}")
        print(f"Năm sinh  : {birth_year}")
        print(f"Tuổi      : {age} tuổi")

    elif choice == '3':
        # Tách lấy các phần thô
        parts = raw_input.split(';')
        clean_name = parts[0].strip()  # "nGuyen vaN aN"
        birth_year_str = parts[1].strip()  # "2004"

        # Tách tên thành mảng các từ để lấy Họ, Tên đệm, Tên chính
        name_elements = clean_name.split()
        last_name = name_elements[0]  # "nGuyen"
        middle_name = name_elements[1]  # "vaN"
        first_name = name_elements[-1]  # "aN"

        # 1. TẠO EMAIL
        # Lấy chữ cái đầu của Họ [0] + đầu Tên đệm [0] + Tên chính
        raw_email = f"{last_name[0]}{middle_name[0]}{first_name}"
        email = f"{raw_email.lower()}@company.com"

        # 2. TẠO MÃ ID
        # Tên chính viết hoa + 2 ký tự cuối của chuỗi năm sinh (slicing)
        student_id = f"{first_name.upper()}{birth_year_str[-2:]}"

        # 3. IN THẺ THÀNH VIÊN
        # Căn lề f-string: ^ là căn giữa, < là căn trái
        print("\n" + "=" * 35)
        print(f"|{'THẺ THÀNH VIÊN':^33}|")
        print("=" * 35)
        print(f"| ID     : {student_id:<24}|")
        print(f"| Tên    : {clean_name.title():<24}|")
        print(f"| Email  : {email:<24}|")
        print("=" * 35)

    elif choice == '4':
        print("\nCảm ơn bạn đã sử dụng hệ thống. Chào tạm biệt!")
        break  # Kết thúc vòng lặp, thoát chương trình

    else:
        # Bắt lỗi khi nhập ngoài phạm vi 1-4
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")