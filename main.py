import re

vehicles = [
    {
        "id": 1,
        "plate": "78A-12345",
        "type": "ô tô",
        "entry_time": "08:30"
    },
    {
        "id": 2,
        "plate": "78B-67890",
        "type": "xe máy",
        "entry_time": "09:15"
    },
    {
        "id": 3,
        "plate": "78C-11223",
        "type": "ô tô",
        "entry_time": "10:00"
    },
    {
        "id": 4,
        "plate": "78D-44556",
        "type": "xe máy",
        "entry_time": "10:45"
    },
    {
        "id": 5,
        "plate": "78E-77889",
        "type": "ô tô",
        "entry_time": "11:20"
    }
]


while True :
    print("="*50)
    print("         QUẢN LÝ BÃI XE - SMART PARKING          ")
    print("="*50)
    print("""
    1. Check-in (Đăng ký xe vào) 
    2. Báo cáo tồn kho (Hiển thị danh sách)
    3. Tìm kiếm xe (Theo biển số)
    4. Check-out (Xử lý xe ra & Tính phí)
    5. Thoát chương trình""")
    print("="*50)

    select = input("Nhập vào lựa chọn (1-5): ")

    if select.strip() == "":
        print("[Lỗi]: KHông được bỏ trống!!")
        continue

    if not select.strip().isdigit():
        print("[Lỗi]: Vui lòng chỉ nhập số !!!")
        continue

    if int(select) > 5 or int(select) < 1 :
        print("[Lỗi]: Vui lòng nhập từ 1 đến 5 !!!")
        continue
    
    match select:
        case '1':
            while True :
                new_id = max(vehicle["id"] for vehicle in vehicles) + 1
                plate = input("Mời bạn nhập vào biển số xe: ").strip().upper()
                vehicle_type = input("Nhập vào loại xe: ").strip().lower()
                
                # validate type
                if vehicle_type == "xe máy":
                    pattern_plate = r"^(1[1-9]|[2-9][0-9])([A-Z][0-9]|[A-Z]{2})-\d{4,5}$"
                elif vehicle_type == "ô tô":
                    pattern_plate = r"^(1[1-9]|[2-9][0-9])([A-Z]-\d{4,5})$"
                else :
                    print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                    print("="*50)
                    continue
                
                # validate palte
                if not re.match(pattern_plate,plate):
                    print("[Lỗi]: biển số này không phù hợp!")
                    print("="*50)
                    continue
                duplicate = False

                for vehicle in vehicles:
                    if vehicle["plate"] == plate:
                        duplicate = True
                        break

                if duplicate:
                    print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
                    continue

                # input và validate ẻtry time
                entry_time = input("Mời bạn nhập giờ vào (00:00 đến 23:59): ")
                pattern_time = r"^(0[0-9]|1[0-9]|2[0-3]):[0-5][0-9]$"
                if not re.match(pattern_time,entry_time):
                    print("[Lỗi]: Đã nhập sai giờ !! Vui lòn nhập lại")
                    print("="*50)
                    continue
                
                new_vehicle = {
                    "id": new_id,
                    "plate": plate,
                    "type": vehicle_type,
                    "entry_time": entry_time
                }
                vehicles.append(new_vehicle)
                print("check-in thành công")
                print(new_vehicle)
                break
        case '2':
            if len(vehicles) == 0:
                print("[Thông báo: Bãi xe hiện đang trống!]")
            else:
                print("-" * 60)
                print(
                    f"{'ID':<5}  |"
                    f"{'BIỂN SỐ':<15}  |"
                    f"{'LOẠI XE':<15}  |"
                    f"{'GIỜ VÀO':<10}"
                )
                print("-" * 60)

                for vehicle in vehicles:
                    print(
                        f"{vehicle['id']:<5}  |"
                        f"{vehicle['plate']:<15}  |"
                        f"{vehicle['type']:<15}  |"
                        f"{vehicle['entry_time']:<10}"
                )

        case '3':
            search_plate = input("Nhập vào biển số xe cần tìm: ").strip().upper()
            found_vehicle = None
            for vehicle in vehicles:
                if vehicle["plate"] == search_plate :
                    found_vehicle = vehicle
                    break
            if found_vehicle :
                print('Thông tin chi tiết: ',found_vehicle)
            else:
                print(f"[Lỗi]: Không tìm thấy biển số {search_plate} trong hệ thống!")


        case '4':
                while True:
                    exit_plate = input('Nhập biển số xe cần ra: ').strip().upper()

                    found_plate = False
                    for vehicle in vehicles:
                        if vehicle["plate"] == exit_plate :
                            found_plate = True
                            break

                    if not found_plate :
                        print(f"[Lỗi]: Không tìm thấy biển số {exit_plate} trong hệ thống!")
                        break
                    
                    
                    exit_time = input("Mời bạn nhập giờ vào (00:00 đến 23:59): ")
                    pattern_time = r"^(0[0-9]|1[0-9]|2[0-3]):[0-5][0-9]$"
                    if not re.match(pattern_time,exit_time):
                        print("[Lỗi]: Đã nhập sai giờ !! ")
                        print("="*50)
                        break

                    # trích ra entry time 
                    for item in vehicles:
                        if item["plate"] == exit_plate :
                            temp_dict = item["entry_time"]
                            break
                        
                    exit_hour = int(exit_time[:2])
                    exit_minute = int(exit_time[3:])

                    entry_hour = int(temp_dict[:2])
                    entry_minute = int(temp_dict[3:])


                    if exit_hour < entry_hour:
                        print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                        break
                    elif (exit_hour == entry_hour) and (exit_minute < entry_minute ):
                        print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                        break
                    parking_fees = ( (exit_hour * 60 + exit_minute ) - (entry_hour*60 + entry_minute) ) * (3000/60)
                    print(f"Tổng phí phải trả là {parking_fees:,} VNĐ")


                    for i , vehicle in enumerate(vehicles):
                        if vehicle["plate"] == exit_plate:
                            delete_vehicles = vehicles.pop(i)
                            break
                    print(f"[Thành công]: Đã xoá xe ID {delete_vehicles['id']} thành công !")
                    break



        case '5':
            print("Cảm ơn bạn đã sử dụng chương trình !!")
            break