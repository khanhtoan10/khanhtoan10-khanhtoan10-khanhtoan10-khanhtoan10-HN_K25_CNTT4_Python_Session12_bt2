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

def display_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

def view_accounts():
    if not saving_accounts:
        print("Danh sách sổ tiết kiệm hiện đang trống")
        return
    print("\nDanh sách sổ tiết kiệm:")
    for idx, acc in enumerate(saving_accounts, 1):
        print(f"{idx}. Mã số: {acc['account_id']} | Khách hàng: {acc['customer_name']} | "
              f"Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | "
              f"Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")

def main():
    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn: ")
        
        if choice == '1':
            view_accounts()
        elif choice == '2':
            pass
        elif choice == '3':
            pass
        elif choice == '4':
            pass
        elif choice == '5':
            pass
        elif choice == '6':
            pass
        elif choice == '7':
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")

if __name__ == "__main__":
    main()