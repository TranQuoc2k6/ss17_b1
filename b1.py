raw_logs = []
processed_logs = []

def input_and_clear_logs():
    global raw_logs

    print("\n--- NẠP DỮ LIỆU LOG ---")
    user_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")

    if not user_input.strip():
        print("Dữ liệu nhập vào không được để trống!")
        return

    delete_table = str.maketrans("", "", "!@#$")
    cleaned_input = user_input.translate(delete_table)

    raw_logs = [log.strip() for log in cleaned_input.split(";") if log.strip()]

    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")


def filter_warning_logs():
    global raw_logs, processed_logs

    print("\n--- LỌC CẢNH BÁO ---")

    if not raw_logs:
        print("Hệ thống chưa có dữ liệu log thô. Vui lòng chạy Chức năng 1 trước!")
        return

    processed_logs = [
        log for log in raw_logs
        if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]

    if processed_logs:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print("-", log)
    else:
        print("Không tìm thấy cảnh báo nguy hiểm nào.")


def ip_mask_addresses():
    print("\n--- MÃ HÓA IP ---")

    if not processed_logs:
        print("Chưa có log cảnh báo nào được xử lý.")
        return

    masked_log_list = []

    for log in processed_logs:
        words = log.split()

        for i in range(len(words)):
            ip_parts = words[i].split(".")

            if len(ip_parts) == 4:
                ip_parts[2] = "*"
                ip_parts[3] = "*"
                words[i] = ".".join(ip_parts)

        masked_log_list.append(" ".join(words))

    print("Log an toàn: ")

    for i, log in enumerate(masked_log_list, start=1):
        print(f"{i}. {log}")


    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                input_and_clear_logs()
            case "2":
                filter_warning_logs()
            case "3":
                ip_mask_addresses()
            case "4":
                print("Đang đóng hệ thống... Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
