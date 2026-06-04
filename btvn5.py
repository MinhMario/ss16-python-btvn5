er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]
def menu():
    print('''===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====
1. Bảng theo dõi bệnh nhân
2. Tiếp nhận ca cấp cứu mới
3. Cập nhật lại sinh hiệu
4. BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch
5. Xuất viện / Chuyển khoa
6. Thoát chương trình
=================================================''')
def display_dashboard(patients):
    print('BẢNG THEO DÕI CA CẤP CỨU')
    if not patients:
        print('Hiện không có bệnh nhân')
        return
    for i,p in enumerate(patients,start=1):
        parts=p.split("|")
        print(f"{i}.[{parts[0]}] {parts[1]} | Nhịp tim: {parts[2].replace("HR","")} |{parts[3].replace("TEMP",'Nhiệt độ')}")
def admit_patient(patients):
    print("--- TIẾP NHẬN CA CẤP CỨU MỚI ---")

    er_id = input("Nhập mã ER: ").strip().upper()
    if er_id == "":
        print("Mã ER không được để trống!")
        return

    for p in patients:
        if p["er_id"] == er_id:
            print("Mã ca cấp cứu đã tồn tại!")
            return

    name = input("Nhập tên bệnh nhân: ").strip().title()
    if name == "":
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        hr_input = input("Nhập nhịp tim HR: ").strip()
        if hr_input.replace(".", "", 1).isdigit() and float(hr_input) > 0:
            heart_rate = "HR:" + hr_input
            break
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")

    while True:
        temp_input = input("Nhập nhiệt độ TEMP: ").strip()
        if temp_input.replace(".", "", 1).isdigit() and float(temp_input) >= 36.5:
            temp = "TEMP:" + temp_input
            break
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")

    record = er_id + "|" + name + "|" + heart_rate + "|" + temp
    patients.append(record)

    print("\nTiếp nhận ca cấp cứu mới thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(record)
    
def update_vitals(patients):
    search=input('Nhap ma er can cap nhat').strip()
    found=False
    for i,p in enumerate(patients):
        parts=p.split("|")
        if parts[0]==search:
            found=True
            print('Tim thay benh nhan ',parts[1])
            print(f"Sinh hieu hien tai {parts[2]}-{parts[3]}")  
            while True:
                update=input('''ban muon cap nhat
                         1.Nhip tim HR
                         2.Nhiet do TEMP
                         chon loai sinh hieu:''')
                try:
                    update=int(update)
                    if update!=1 and update!=2:
                        print('Lua chon khong hop le')
                    else:
                        break
                except ValueError:
                    print('Khong hop le')
            if update==1:
                new_hr=input('Nhap nhip tim moi').strip()
                if not new_hr.isdigit():
                    print('Sinh hieu khong hop le')
                    return
                parts[2]=new_hr
                new_record="|".join(parts)
                patients[i]=new_record
            if update==2:
                new_temp=input('Nhap nhiet do moi').strip()
                if not new_temp.replace(".","",1).isdigit() or float(new_temp) >= 36.5:
                    print('Sinh hieu khong hop le')
                    return
                parts[3]=new_temp
                new_record_temp="|".join(parts)
                patients[i]=new_record_temp
def trigger_red_alert(patients):
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return

    alert_list = []
    for p in patients:
        parts = p.split("|")
        hr = int(parts[2].split(":")[1])        
        temp = float(parts[3].split(":")[1])    
        if hr > 100 or temp >= 39.0:
            alert_list.append(parts)

    if not alert_list:
        print("--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
        return

    print("!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")
    for idx, parts in enumerate(alert_list, 1):
        print(f"{idx}. [{parts[0]}] {parts[1]} | HR: {parts[2].split(':')[1]} bpm | TEMP: {parts[3].split(':')[1]} °C | CẦN XỬ LÝ KHẨN CẤP")
    print("-----------------------------------------------------")
    print(f"Tổng số ca nguy kịch: {len(alert_list)}")


def discharge_patient(patients):
    print("--- XUẤT VIỆN / CHUYỂN KHOA ---")

    search = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()
    if search == "":
        print("Mã ER không được để trống!")
        return

    for i, p in enumerate(patients):
        parts = p.split("|")
        if parts[0] == search:
            patients.pop(i)
            print(f"Đã chuyển khoa thành công cho bệnh nhân {parts[1]}!")
            return

    print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
while True:
        menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-6!")
            continue

        match int(choice):
            case 1: display_dashboard(er_patients)
            case 2: admit_patient(er_patients)
            case 3: update_vitals(er_patients)
            case 4: trigger_red_alert(er_patients)
            case 5: discharge_patient(er_patients)
            case 6:
                print("Kết thúc ca trực. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-6!")
