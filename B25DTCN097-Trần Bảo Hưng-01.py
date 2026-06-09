workers = [
    {
        "id": "NV001",
        "name": "Nguyen Van A",
        "salary": 400000,
        "day_work": 25,
        "salary_plus": 1500000,
        "total": 0,
        "status": ""
    }
]

def main_menu():
    while True:
        print("--- PHÒNG QUẢN LÍ HỖ TRỢ NHÂN SỰ ---")
        print("1. Hiển thị danh sách nhân viên")
        print("2. Tiếp nhận nhân viên mới")
        print("3. Cập nhật thông tin và ngày công")
        print("4. Xóa nhân viên")
        print("5.Tìm kiếm nhân viên")
        print("6. Thống kê quỹ lương và nhân sự")
        print("7. Phân loại thu thập tự động")
        print("8. Thoát chương trình")
        try:
            choice = input("Nhập chức năng mà bạn muốn sử dụng: ")
            choice = int(choice)
        except ValueError:
            print("Lỗi kiểu dữ liệu nhập vào. Vui lòng nhập lại.")
            continue
        if choice == 1:
            Choice1(workers)
        elif choice == 2:
            Choice2(workers)
        elif choice == 3:
            Choice3(workers)
        elif choice == 4:
            print()
        elif choice == 5:
            print()
        elif choice == 6:
            print()
        elif choice == 7:
            print()
        elif choice == 8:
            print("Thoát chương trình. Tạm biệt.")
            break
        else:
            print("Nhập sai chức năng sử dụng. Vui lòng nhập lại (Từ 1-8).")
            
def check_total(list):
    global total
    global status
    for i in list:
        if i["salary"] and i["day_work"] and i["salary_plus"] <= 0:
            print("Tiền lương, số ngày làm, hoặc tiền phụ cấp không được để âm")
            break
        else:
            total_check = (i["salary"]*i["day_work"])+i["salary_plus"]
            i["total"] += total_check
            if total_check < 9000000:
                status_check = "Thấp"
            elif total_check < 15000000:
                status_check = "Trung bình"
            elif total_check < 30000000:
                status_check = "Khá"
            else:
                status_check = "Cao"
            i["status"] = status_check

def Choice1(list):
    if len(list) == 0:
        print("Danh sách nhân viên đang rỗng. Không in ra được")
        return
    else:
        print("---- DANH SÁCH NHÂN VIÊN TRONG DOANH NGHIỆP ----")
        print(f"{'MÃ ĐỊNH DANH':<13}| {'HỌ VÀ TÊN':<15}| {'LƯƠNG NGÀY CƠ BẢN':<18}| {'SỐ NGÀY CÔNG':<14}| {'TIỀN PHỤ CẤP':<15}| {'TỔNG THU NHẬP':<15}| {'PHÂN LOẠI THU NHẬP':<19}")
        print("------------------------------------------------------------")
        for i in list:
            check_total(workers)
            print(f"{i["id"]:<13}| {i["name"]:<15}| {i["salary"]:<18}| {i["day_work"]:<14}| {i["salary_plus"]:<15}| {i["total"]:<15}| {i["status"]:<19}")
        print("------------------------------------------------------------")
        
def Choice2(list):
    new_id = input("Nhập mã nhân viên mới: ").strip().upper()
    if new_id == list["id"]:
        print("Id này đã tồn tại.")
        return
    else:
        while True:
            try:
                new_name = input("Nhập tên nhân viên mới bạn cần thêm: ")
                new_salary = input("Nhập lương ngày cho nhân viên mới: ")
                new_salary = int(new_salary)
                new_day_work = input("Nhập số ngày công của nhân viên mới: ")
                new_day_work = int(new_day_work)
                new_salary_plus = input("Nhập lương phụ cấp cho nhân viên mới: ")
                new_salary_plus = int(new_salary_plus)
            except ValueError:
                print("Lỗi sai kiêu nhập dữ liệu. Vui lòng nhập lại.")
                continue
            new_worker = [
                {
                    "id": new_id,
                    "name": new_name,
                    "salary": new_salary,
                    "day_work": new_day_work,
                    "salary_plus": new_salary_plus,
                    "total": 0,
                    "status": ""
                }
            ]
            check_total(new_worker)
            workers.append(new_worker)
            
def Choice3(list):
    for i in list:
        find_id = input("Nhập id tìm kiếm trong danh sách: ")
        if find_id not in i["id"]:
            print("Nhân viên bạn cần tìm không tồn tại.")
        else:
            while True:
                try:
                    new_salary = input("Nhập lương ngày mới: ")
                    new_salary = int(new_salary)
                    new_day_work = input("Nhập số ngày công mới: ")
                    new_day_work = int(new_day_work)
                    new_salary_plus = input("Nhập lương phụ cấp mới: ")
                    new_salary_plus = int(new_salary_plus)
                except ValueError:
                    print("Lỗi sai kiêu nhập dữ liệu. Vui lòng nhập lại.")
                    continue
                i["salary"]= new_salary
                i["day_work"]= new_day_work
                i["salary_plus"]= new_salary_plus

def Choice4():
    print
main_menu()
check_total(workers)