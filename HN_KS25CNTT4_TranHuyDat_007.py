economy_transaction = [{
    "id": "TX001",
    "reason": "Thu tien ban hang thang 5",
    "type": "Thu",
    "sub_money": 25000000,
    "tax": 10,
    "total_money": 27500000,
    "level": "Lớn"
}]

# Hàm hỗ trợ
def find_transaction_index(tr_id: str):
    return next((i for i, tr in enumerate(economy_transaction) if tr_id == tr['id']),-1)


def ranking_transaction(total_money: int):
    if total_money < 2000000:
        return "Nhỏ"
    elif total_money < 10000000:
        return "Vừa"
    elif total_money < 50000000:
        return "Lớn"
    else: 
        return "Rất lớn"

def float_input(float_name: str):
    while True:
        try:
            money = float(input(f"Nhập {float_name} của giao dịch: "))

            if money <= 0:
                print(f"{float_name.capitalize()} phải là số thực hoặc số nguyên lớn hơn không")
                continue
            return money
        except ValueError:
            print("Dữ liệu không hợp lệ")
            continue

def string_input(string_name: str):
    while True:
        string = input(f"Nhập {string_name} của giao dịch: ").strip()

        if not string:
            print(f"{string_name.capitalize()} không được để trống")
        else:
            return string

# Hàm chức năng
def display_transactions(transaction_list: list):
    if not transaction_list:
        print("Danh sách giao dịch hiện đang trống")
        return
    
    print("\n=== NHẬT KÍ GIAO DỊCH ===")
    print(f"{'Mã GD': <7} | {'Nội dung': <30} | {'Loại GD': <8} | {'Số tiền phát sinh': <25} | {'Thuế': <6} | {'Số tiền thực tế': <25} | Quy mô")
    print("="*130)

    for tr in transaction_list:
        print(f"{tr['id']: <7} | {tr['reason']: <30} | {tr['type']: <8} | {tr['sub_money']: <25.2f} | {tr['tax']: <6} | {tr['total_money']: <25.2f} | {tr['level']} ")
        print("-"*130)

def add_transaction():
    while True:
        transaction_id = string_input("ID").strip().upper()

        if find_transaction_index(transaction_id) != -1:
            print("Mã giao dịch đã tồn tại yêu cầu nhập mã khác")
            continue
        break

    transaction_reason = string_input("nội dung")

    while True:
        transaction_type = string_input("loại giao dịch").capitalize()

        if transaction_type.lower() not in ["thu", "chi"]:
            print("Mã giao dịch chỉ được nhập thu hoặc chi")
            continue
        break
    
    sub_money = float_input("số tiền phát sinh")
    tax = float_input("thuế")

    total_money = sub_money * (1 + tax / 100)

    economy_transaction.append({
        "id": transaction_id,
        "reason": transaction_reason,
        "type": transaction_type,
        "sub_money": sub_money,
        "tax": tax,
        "total_money": total_money,
        "level": ranking_transaction(total_money)
    })

def update_transaction():
    transaction_id = string_input("ID").strip().upper()

    index = find_transaction_index(transaction_id)

    if index == -1:
        print("Không tìm thấy mã giao dịch")
        return
    
    transaction = economy_transaction[index]

    while True:
        new_transaction_type = string_input("loại giao dịch").capitalize()

        if new_transaction_type.lower() not in ["thu", "chi"]:
            print("Mã giao dịch chỉ được nhập thu hoặc chi")
            continue
        break

    new_sub_money = float_input("số tiền phát sinh mới")
    new_tax = float_input("thuế mới")
    new_total_money = new_sub_money * (1 + new_tax / 100)

    transaction['reason'] = string_input("nội dung mới")
    transaction['type'] = new_transaction_type
    transaction['sub_money'] = new_sub_money
    transaction['tax'] = new_tax
    transaction['total_money'] = new_total_money
    transaction['level'] = ranking_transaction(new_total_money)

def remove_transaction():
    transaction_id = string_input("ID").strip().upper()

    index = find_transaction_index(transaction_id)

    if index == -1:
        print("Không tìm thấy mã giao dịch")
        return
    
    confirm = input(f"Xác nhận xóa giao dịch {economy_transaction[index]['id']}? (Y/N): ").strip().lower()

    if confirm == 'y':
        economy_transaction.pop(index)
        print("Đã xóa thành công giao dịch")
    elif confirm =='n':
        print("Đã hủy bỏ xóa giao dịch")
    else:
        print("Lựa chọn không hợp lệ")
    
def find_transaction():
    print("\n=== TÌM GIAO DỊCH ===")
    print("1. Theo mã giao dịch")
    print("2. Theo nội dung/ lí do thu chi")

    choice = input("Lựa chọn của bạn là: ").strip()

    match choice:
        case '1':
            transaction_id = string_input("ID").strip().upper()

            index = find_transaction_index(transaction_id)

            if index == -1:
                print("Không tìm thấy mã giao dịch")
            else:
                display_transactions([economy_transaction[index]])   

        case '2':
            keyword = string_input("keyword").lower()

            results = [tr for tr in economy_transaction if keyword in tr['reason'].lower()]

            if not results:
                print("Không tìm thấy giao dịch nào")
            else:
                display_transactions(results)    

        case _:
            print("Lựa chọn không hợp lệ")   

def money_analyze():
    print("\n=== THỐNG KÊ QUY MÔ GIAO DỊCH ===")
    stats = {"Rất lớn": 0, "Lớn": 0, "Vừa": 0, "Nhỏ": 0}

    for tr in economy_transaction:
        if tr['level'] in stats:
            stats[tr['level']] += 1

    print("Tổng số giao dịch quy mô rất lớn là: ",stats['Rất lớn'])
    print("Tổng số giao dịch quy mô lớn là: ",stats['Lớn'])
    print("Tổng số giao dịch quy mô vừa là: ",stats['Vừa'])
    print("Tổng số giao dịch quy mô nhỏ là: ",stats['Nhỏ'])

def main():
    while True:
        print("\n=== MENU QUẢN LÍ GIAO DỊCH THU CHI ===")
        print("1. Hiển thị nhật kí giao dịch")
        print("2. Ghi nhận giao dịch mới")
        print("3. Cập nhập chứng từ giao dịch")
        print("4. Xóa giao dịch lỗi")
        print("5. Tìm kiếm giao dịch")
        print("6. Thống kê dòng tiền")
        print("7. Thoát")
        choice = input("Nhập lựa chọn của bạn: ").strip()

        match choice:
            case '1':
                display_transactions(economy_transaction)
            
            case '2':
                add_transaction()
            
            case '3':
                update_transaction()
            
            case '4':
                remove_transaction()
            
            case '5':
                find_transaction()
            
            case '6':
                money_analyze()

            case '7':
                print("Đang thoát chương trình")
                break

            case _:
                print("Lựa chọn không hợp lệ")

main()