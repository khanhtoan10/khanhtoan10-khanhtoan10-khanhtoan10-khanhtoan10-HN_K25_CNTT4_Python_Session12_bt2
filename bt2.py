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
    choice = input("""\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK ====="
                   1. Xem danh sách sổ tiết kiệm
                   2. Mở sổ tiết kiệm mới
                   3. Cập nhật thông tin sổ tiết kiệm
                   4. Tất toán hoặc xóa sổ tiết kiệm
                   5. Tính lãi dự kiến khi đến hạn
                   6. Kiểm tra điều kiện rút trước hạn
                   7. Thoát chương trình
                   Nhập lựa chọn của bạn: """)

    match choice:
        case "1":
            if not saving_accounts:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                for idx, acc in enumerate(saving_accounts, 1):
                    print(f"{idx}. Mã số: {acc['account_id']} | Khách hàng: {acc['customer_name']} | "
                          f"Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | "
                          f"Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")
        case "2":
            acc_id = input("Nhập mã số tiết kiệm: ").strip().upper()
            if any(a['account_id'] == acc_id for a in saving_accounts):
                print("Mã số tiết kiệm đã tồn tại!")
            else:
                name = input("Nhập tên khách hàng: ").strip()
                if not name:
                    print("Tên khách hàng không được để trống")
                else:
                    try:
                        bal = int(input("Nhập số tiền gửi: "))
                        term = int(input("Nhập kỳ hạn gửi theo tháng: "))
                        rate = float(input("Nhập lãi suất năm: "))
                        if bal <= 0 or term <= 0 or rate <= 0: raise ValueError
                        saving_accounts.append({"account_id": acc_id, "customer_name": name, "balance": bal, "term_months": term, "interest_rate": rate, "status": "active"})
                        print("Mở sổ thành công!")
                    except ValueError:
                        print("Số tiền gửi hoặc kỳ hạn phải là số nguyên dương, lãi suất là số thực > 0!")
        case "3":
            acc_id = input("Nhập mã số tiết kiệm cần cập nhật: ").strip().upper()
            acc = next((a for a in saving_accounts if a['account_id'] == acc_id), None)
            if not acc: print("Không tìm thấy mã số tiết kiệm!")
            elif acc['status'] == "closed": print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
            else:
                name = input("Nhập tên khách hàng mới: ").strip()
                if not name: print("Tên khách hàng không được để trống")
                else:
                    try:
                        bal = int(input("Nhập số tiền gửi mới: "))
                        term = int(input("Nhập kỳ hạn mới: "))
                        rate = float(input("Nhập lãi suất năm mới: "))
                        if bal <= 0 or term <= 0 or rate <= 0: raise ValueError
                        acc.update({"customer_name": name, "balance": bal, "term_months": term, "interest_rate": rate})
                        print("Cập nhật thành công!")
                    except ValueError: print("Dữ liệu nhập không hợp lệ!")
        case "4":
            acc_id = input("Nhập mã số tiết kiệm cần tất toán: ").strip().upper()
            acc = next((a for a in saving_accounts if a['account_id'] == acc_id), None)
            if not acc: print("Không tìm thấy mã số tiết kiệm!")
            else:
                acc['status'] = "closed"
                print("Tất toán thành công!")
        case "5":
            acc_id = input("Nhập mã số tiết kiệm cần tính lãi: ").strip().upper()
            acc = next((a for a in saving_accounts if a['account_id'] == acc_id), None)
            if not acc: print("Không tìm thấy mã số tiết kiệm!")
            elif acc['status'] == "closed": print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
            else:
                interest = (acc['balance'] * acc['interest_rate'] / 100) * (acc['term_months'] / 12)
                print(f"Tiền lãi dự kiến: {interest:,.0f}, Tổng tiền nhận khi đến hạn: {acc['balance'] + interest:,.0f}")
        case "6":
            acc_id = input("Nhập mã số tiết kiệm cần kiểm tra: ").strip().upper()
            acc = next((a for a in saving_accounts if a['account_id'] == acc_id), None)
            if not acc: print("Không tìm thấy mã số tiết kiệm!")
            elif acc['status'] == "closed": print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
            else:
                try:
                    months = int(input("Nhập số tháng thực gửi: "))
                    if months <= 0: raise ValueError
                    if months < acc['term_months']:
                        interest = (acc['balance'] * 0.5 / 100) * (months / 12)
                        print(f"Rút trước hạn. Tiền lãi: {interest:,.0f}, Tổng nhận: {acc['balance'] + interest:,.0f}")
                    else:
                        interest = (acc['balance'] * acc['interest_rate'] / 100) * (months / 12)
                        print(f"Đủ điều kiện lãi đúng hạn. Tiền lãi: {interest:,.0f}, Tổng nhận: {acc['balance'] + interest:,.0f}")
                except ValueError: print("Số tháng thực gửi không hợp lệ!")
        case "7":
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")