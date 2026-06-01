# 1. Input
# - Người dùng chọn menu (1-7)
# - Mã sổ tiết kiệm
# - Tên khách hàng
# - Số tiền gửi
# - Kỳ hạn gửi (tháng)
# - Lãi suất năm
# - Số tháng thực gửi

# 2. Output
# - Hiển thị danh sách sổ tiết kiệm
# - Thông báo mở/cập nhật/tất toán thành công
# - Thông báo lỗi khi dữ liệu không hợp lệ
# - Tiền lãi dự kiến
# - Tiền thực nhận khi rút trước hạn

# 3. Giải pháp
# - Dùng List chứa Dictionary để lưu sổ tiết kiệm
# - Dùng while True hiển thị menu
# - Dùng for để tìm sổ theo mã
# - Chuẩn hóa mã bằng strip() và upper()
# - Không dùng try-except
# - Kiểm tra số bằng isdigit()

# 4. Chức năng
# - Xem danh sách sổ tiết kiệm
# - Mở sổ mới
# - Cập nhật sổ
# - Tất toán sổ
# - Tính lãi dự kiến
# - Kiểm tra rút trước hạn
# - Thoát

# 5. Edge Cases
# - Mã sổ trùng
# - Mã sổ không tồn tại
# - Tên khách hàng rỗng
# - Số tiền gửi/kỳ hạn không hợp lệ
# - Lãi suất không hợp lệ
# - Thao tác trên sổ đã tất toán
# - Số tháng thực gửi không hợp lệ
# - Nhập sai menu

saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    choice = input("""
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình

Nhập lựa chọn của bạn:
""")

    match choice:

        case "1":
            if saving_accounts == []:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                print("\nDanh sách sổ tiết kiệm:")
                for i, account in enumerate(saving_accounts):
                    print(
                        f"{i+1}. Mã sổ: {account['account_id']} | "
                        f"Khách hàng: {account['customer_name']} | "
                        f"Số tiền gửi: {account['balance']} | "
                        f"Kỳ hạn: {account['term_months']} tháng | "
                        f"Lãi suất: {account['interest_rate']}%/năm | "
                        f"Trạng thái: {account['status']}"
                    )

        case "2":
            account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()

            is_exist = False

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    is_exist = True
                    break

            if is_exist:
                print("Mã sổ tiết kiệm đã tồn tại!")
                continue

            customer_name = input("Nhập tên khách hàng: ").strip()

            if customer_name == "":
                print("Tên khách hàng không được để trống")
                continue

            balance = input("Nhập số tiền gửi: ").strip()

            if not balance.isdigit() or int(balance) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            term_months = input("Nhập kỳ hạn gửi theo tháng: ").strip()

            if not term_months.isdigit() or int(term_months) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            interest_rate = input("Nhập lãi suất năm: ").strip()

            if not interest_rate.replace(".", "", 1).isdigit() or float(interest_rate) <= 0:
                print("Lãi suất không hợp lệ!")
                continue

            new_account = {
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": int(balance),
                "term_months": int(term_months),
                "interest_rate": float(interest_rate),
                "status": "active"
            }

            saving_accounts.append(new_account)

            print("Mở sổ tiết kiệm thành công!")

        case "3":
            account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()

            found_account = None

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found_account = account
                    break

            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue

            if found_account["status"] == "closed":
                print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                continue

            customer_name = input("Nhập tên khách hàng mới: ").strip()

            if customer_name == "":
                print("Tên khách hàng không được để trống")
                continue

            balance = input("Nhập số tiền gửi mới: ").strip()

            if not balance.isdigit() or int(balance) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            term_months = input("Nhập kỳ hạn mới theo tháng: ").strip()

            if not term_months.isdigit() or int(term_months) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            interest_rate = input("Nhập lãi suất năm mới: ").strip()

            if not interest_rate.replace(".", "", 1).isdigit() or float(interest_rate) <= 0:
                print("Lãi suất không hợp lệ!")
                continue

            found_account["customer_name"] = customer_name
            found_account["balance"] = int(balance)
            found_account["term_months"] = int(term_months)
            found_account["interest_rate"] = float(interest_rate)

            print("Cập nhật sổ tiết kiệm thành công!")

        case "4":
            account_id = input("Nhập mã sổ tiết kiệm cần tất toán: ").strip().upper()

            found_account = None

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found_account = account
                    break

            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm")
            else:
                found_account["status"] = "closed"
                print("Tất toán sổ tiết kiệm thành công!")

        case "5":
            account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()

            found_account = None

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found_account = account
                    break

            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue

            if found_account["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue

            interest = (
                found_account["balance"]
                * found_account["interest_rate"]
                / 100
                * found_account["term_months"]
                / 12
            )

            total_money = found_account["balance"] + interest

            print(f"Tiền lãi dự kiến: {interest:,.0f}")
            print(f"Tổng tiền nhận khi đến hạn: {total_money:,.0f}")

        case "6":
            account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()

            found_account = None

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found_account = account
                    break

            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue

            if found_account["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue

            actual_months = input("Nhập số tháng thực gửi: ").strip()

            if not actual_months.isdigit() or int(actual_months) <= 0:
                print("Số tháng thực gửi không hợp lệ!")
                continue

            actual_months = int(actual_months)

            if actual_months < found_account["term_months"]:
                interest_rate = 0.5
                print("Khách hàng rút trước hạn")
            else:
                interest_rate = found_account["interest_rate"]
                print("Khách hàng đủ điều kiện hưởng lãi đúng hạn")

            interest = (
                found_account["balance"]
                * interest_rate
                / 100
                * actual_months
                / 12
            )

            total_money = found_account["balance"] + interest

            print(f"Tiền lãi thực nhận: {interest:,.0f}")
            print(f"Tổng tiền thực nhận: {total_money:,.0f}")

        case "7":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")