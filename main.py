class BankAccount:
    def __init__(self, id, owner_name, bank_name, initial_balance, deposit_amount, withdraw_amount , transaction_fee):
        self.id = id
        self.owner_name = owner_name
        self.bank_name = bank_name
        self.initial_balance = initial_balance
        self.deposit_amount = deposit_amount
        self.withdraw_amount = withdraw_amount
        self.transaction_fee = transaction_fee
        self.final_balance = 0
        self.balance_type = ""
        self.calculate_final_balance()
        self.classify_balance()
        
    def calculate_final_balance(self):
        self.final_balance = self.initial_balance + self.deposit_amount - self.withdraw_amount - self.transaction_fee
    
    def classify_balance(self):
        if self.final_balance < 0:
            self.balance_type = "Âm"
        elif self.final_balance < 5000000:
            self.balance_type = "Thấp"
        elif self.final_balance < 50000000:
            self.balance_type = "Trung Bình"
        else:
            self.balance_type = "Cao"
    
class BankAccountManager:
    def __init__(self):
        self.accounts = []
        
    def add_account(self):
        id = input("Vui lòng nhập mã tài khoản: ")
        owner_name = input("Nhập tên chủ tài khoản: ")
        bank_name = input("Nhập tên ngân hàng: ")
        initial_balance = int(input("Nhập số dư ban đầu: "))
        deposit_amount = int(input("Nhập số tiền nạp: "))
        withdraw_amount = int(input("Nhập số tiền rút: "))
        transaction_fee = int(input("Nhập phí giao dịch: "))
        
        account = BankAccount(
            id,
            owner_name,
            bank_name,
            initial_balance,
            deposit_amount,
            withdraw_amount,
            transaction_fee
        )
        
        self.accounts.append(account)
        
        print("Thêm thành công!")

    def show_all(self):
        if len(self.accounts) == 0:
            print("Danh sách tài khoản đang rỗng!")
        else:
            print("-"*102)
            print(f"{'ID':<5}|{'Owner Name':<25}|{'Bank Name':<15}|{'Initial balance':<10}|{'Deposit amount':<10}|{'Withdraw amount':<10}|{'Transaction fee':<10}|{'Final balance':<10}|{'Balance type':<7}")
            print("-"*102)
            for account in self.accounts:
                print(f"{account.id:<5}|{account.owner_name:<25}|{account.bank_name:<15}|{account.initial_balance:<10}|{account.deposit_amount:<10}|{account.withdraw_amount:<10}|{account.transaction_fee:<10}|{account.final_balance:<10}|{account.balance_type:<7}")
            print("-"*102)
        
    def update_account(self):
        find_id = input("Nhập mã tài khoản cần cập nhật: ")
        for account in self.accounts:
            if find_id == account.id:
                account.initial_balance = int(input("Nhập số dư ban đầu mới: "))
                account.deposit_amount = int(input("Nhập số tiền nạp mới: "))
                account.withdraw_amount = int(input("Nhập số tiền rút mới: "))
                account.transaction_fee = int(input("Nhập phí giao dịch mới: "))
                BankAccount.calculate_final_balance()
                BankAccount.classify_balance()
                print("Cập nhật tài khoản thành công!")
        print("Không tìm thấy tài khoản")               

    def delete_account(self):
        delete_id = input("Nhập mã tài khoản cần xóa: ")
        
        for account in self.accounts:
            if delete_id != account.id:
                print("Không tìm thấy tài khoản cần xóa!")
            else:
                complete = input("Bạn có chắc muốn xóa tài khoản này không?(Y/N): ")
                if complete == "y".lower():
                    self.accounts.remove(account)
                    print("Xóa tài khoản thành công!")
                else:
                    print("Hủy thao tác!")
    
    def seach_account(self):
        name = input("Nhập tên sinh viên cần tìm: ").strip()

        found = False

        print("-"*102)
        print(f"{'ID':<5}|{'Owner Name':<25}|{'Bank Name':<15}|{'Initial balance':<10}|{'Deposit amount':<10}|{'Withdraw amount':<10}|{'Transaction fee':<10}|{'Final balance':<10}|{'Balance type':<7}")
        print("-"*102)
        for account in self.accounts:
            if name.lower() in account.owner_name.lower():
                print(f"{account.id:<5}|{account.owner_name:<25}|{account.bank_name:<15}|{account.initial_balance:<10}|{account.deposit_amount:<10}|{account.withdraw_amount:<10}|{account.transaction_fee:<10}|{account.final_balance:<10}|{account.balance_type:<7}")
                print("-"*102)

        if not found:
            print("Không tìm thấy tài khoản phù hợp")
    
account = BankAccountManager()

while True:
    print("===============MENU===============")
    print("1. Hiển thị danh sách tài khoản")    
    print("2. Thêm tài khoản mới")    
    print("3. Cập nhật tài khoản")    
    print("4. Xóa tài khoản")    
    print("5. Tìm kiếm tài khoản")    
    print("6. Thoát")
    print("="*34)
    
    choice = int(input("Nhập lựa chọn của bạn(1 - 6): "))
    
    match choice:
        case 1:
            account.show_all()
        case 2:
            account.add_account()
        case 3:
            account.update_account()
        case 4:
            account.delete_account()
        case 5:
            account.seach_account()
        case 6:
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý tài khoản ngân hàng!")
            break
        case "_":
            print("Lựa chọn không hợp lệ")
