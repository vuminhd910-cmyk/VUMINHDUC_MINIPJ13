import datetime

parking_lot = []
id_counter = 1

while True:
    print("==================================================")
    print("          QUẢN LÝ BÃI XE - SMART PARKING          ")
    print("==================================================")
    print("   1. Check-in (Đăng ký xe vào)")
    print("   2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("   3. Tìm kiếm xe (Theo biển số)")
    print("   4. Check-out (Xử lý xe ra & Tính phí)")
    print("   5. Thoát chương trình")
    print("==================================================")
    
    try:
        choice = int(input("Nhập lựa chọn của bạn (1-5): ").strip())
    except ValueError:
        print("\n[ERR-01]: Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.\n")
        continue

    if choice == 1:
        print("\n--- TIẾN HÀNH CHECK-IN ---")
        
        while True:
            plate = input("Nhập biển số xe: ").strip().upper()
            if not plate:
                print("[ERR-02]: Biển số xe không được để trống!")
                continue
            
            duplicate = False
            for car in parking_lot:
                if car['plate'] == plate:
                    duplicate = True
                    break
            
            if duplicate:
                print(f"[ERR-03]: Lỗi logic! Xe có biển số {plate} hiện đã ở trong bãi!")
                continue
            break
        
        while True:
            print("Chọn loại xe: 1 (Xe máy) | 2 (Ô tô)")
            try:
                type_input = int(input("Nhập lựa chọn: ").strip())
                if type_input not in [1, 2]:
                    print("[ERR-02]: Loại xe phải là 1 (Xe máy) hoặc 2 (Ô tô). Vui lòng chọn lại!")
                    continue
                
                if type_input == 1:
                    vehicle_type = "Xe may"
                else:
                    vehicle_type = "O to"
                break
            except ValueError:
                print("[ERR-01]: Kiểu dữ liệu không hợp lệ! Vui lòng nhập số nguyên (1 hoặc 2).")

        while True:
            try:
                time_in_input = input("Nhập giờ vào (Định dạng HH:MM - Ví dụ 08:30): ").strip()
                if not time_in_input:
                    print("[ERR-02]: Giờ vào không được để trống!")
                    continue
                
                parts = time_in_input.split(':')
                if len(parts) != 2:
                    print("[ERR-02]: Sai định dạng! Phải chứa ký tự ':' (VD: 14:15)")
                    continue
                
                h_in = int(parts[0])
                m_in = int(parts[1])
                
                if 0 <= h_in < 24 and 0 <= m_in < 60:
                    time_in_hour = h_in
                    time_in_str = f"{h_in:02d}:{m_in:02d}"
                    break
                else:
                    print("[ERR-02]: Giờ phải từ 0-23 và Phút từ 0-59!")
            except ValueError:
                print("[ERR-01]: Ngoại lệ kiểu dữ liệu! Giờ và phút phải là số nguyên.")

        new_vehicle = {
            "id": id_counter,
            "plate": plate,
            "type": vehicle_type,
            "time_in": time_in_hour,
            "time_in_str": time_in_str
        }
        parking_lot.append(new_vehicle)
        id_counter += 1
        print(f"\n=> CHECK-IN THÀNH CÔNG! Thẻ số ID: {new_vehicle['id']} lúc {time_in_str}\n")

    elif choice == 2:
        print("\n--- BÁO CÁO TỒN KHÔ ---")
        if len(parking_lot) == 0:
            print("[ERR-EMPTY]: Hiện tại bãi xe trống. Không có dữ liệu để hiển thị.\n")
        else:
            print(f"{'ID':<6} | {'BIỂN SỐ XE':<15} | {'LOẠI XE':<12} | {'GIỜ VÀO':<10}")
            print("-" * 52)
            for car in parking_lot:
                print(f"{car['id']:<6} | {car['plate']:<15} | {car['type']:<12} | {car['time_in_str']:<10}")
            print(f"-> Tổng số xe tồn kho: {len(parking_lot)} xe.\n")

    elif choice == 3:
        print("\n--- TÌM KIẾM XE ---")
        search_plate = input("Nhập biển số xe cần tìm: ").strip().upper()
        if not search_plate:
            print("[ERR-02]: Thông tin nhập không được để trống!\n")
            continue
            
        found_car = None
        for car in parking_lot:
            if car['plate'] == search_plate:
                found_car = car
                break
                
        if found_car is not None:
            print("\n[THÔNG TIN XE ĐƯỢC TÌM THẤY]:")
            print(f" + ID Vé: {found_car['id']}")
            print(f" + Biển số: {found_car['plate']}")
            print(f" + Loại xe: {found_car['type']}")
            print(f" + Giờ vào: {found_car['time_in_str']}\n")
        else:
            print(f"\n[ERR-04]: Không tìm thấy xe có biển số {search_plate} trong hệ thống!\n")

    elif choice == 4:
        print("\n--- TIẾN HÀNH CHECK-OUT ---")
        out_plate = input("Nhập biển số xe ra: ").strip().upper()
        if not out_plate:
            print("[ERR-02]: Biển số xe không được bỏ trống!\n")
            continue

        target_car = None
        for car in parking_lot:
            if car['plate'] == out_plate:
                target_car = car
                break

        if target_car is None:
            print(f"\n[ERR-04]: Lỗi tác vụ. Không tìm thấy xe {out_plate} đang gửi tại bãi!\n")
            continue

        while True:
            try:
                print(f"-> Giờ vào ghi nhận: {target_car['time_in_str']}")
                time_out_input = input("Nhập giờ ra (Định dạng HH:MM): ").strip()
                if not time_out_input:
                    print("[ERR-02]: Giờ ra bắt buộc phải điền thông tin!")
                    continue
                
                parts_out = time_out_input.split(':')
                if len(parts_out) != 2:
                    print("[ERR-02]: Định dạng sai! (Ví dụ đúng: 17:45)")
                    continue
                
                h_out = int(parts_out[0])
                m_out = int(parts_out[1])
                
                if not (0 <= h_out < 24 and 0 <= m_out < 60):
                    print("[ERR-02]: Giá trị giờ/phút không tồn tại thực tế!")
                    continue

                if h_out < target_car['time_in']:
                    print(f"[ERR-05]: Lỗi logic! Giờ ra ({h_out:02d}:{m_out:02d}) không được nhỏ hơn giờ vào ({target_car['time_in_str']}). Hãy nhập lại!")
                    continue
                
                time_out_hour = h_out
                time_out_str = f"{h_out:02d}:{m_out:02d}"
                break
            except ValueError:
                print("[ERR-01]: Lỗi kiểu dữ liệu nhập! Vui lòng nhập số theo mẫu HH:MM.")

        duration = time_out_hour - target_car['time_in']
        if duration <= 0:
            duration = 1
            
        if target_car['type'] == "Xe may":
            rate = 5000
        else:
            rate = 20000
            
        total_fee = duration * rate

        print("\n" + "="*40)
        print("          HÓA ĐƠN THANH TOÁN          ")
        print("=" * 40)
        print(f" Biển số xe:  {target_car['plate']}")
        print(f" Phân loại:   {target_car['type']}")
        print(f" Thời gian:   {target_car['time_in_str']} -> {time_out_str} ({duration} giờ)")
        print(f" THÀNH TIỀN:  {total_fee:,} VND")
        print("=" * 40)

        parking_lot.remove(target_car)
        print("=> Đã xóa xe khỏi danh sách bãi dữ liệu thành công!\n")

    elif choice == 5:
        print("\nĐang đóng hệ thống... Đã thoát Smart Parking thành công!")
        break

    else:
        print("\n[ERR-01]: Lựa chọn nằm ngoài danh mục. Vui lòng nhập từ 1 đến 5.\n") 