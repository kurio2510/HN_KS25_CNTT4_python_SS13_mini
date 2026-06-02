parking_lot = [
    {
        "id": 1,
        "plate": "29A12345",
        "type": "O to",
        "entry_time": 8
    },
    {
        "id": 2,
        "plate": "30B67890",
        "type": "Xe may",
        "entry_time": 9
    }
]
next_id = 3
while True:
    print("\n===== SMART PARKING SYSTEM =====")
    print("1. Check-in")
    print("2. Bao cao ton kho")
    print("3. Tim kiem xe")
    print("4. Check-out")
    print("5. Thoat")
    try:
        choice = int(input("Nhap lua chon: "))
    except ValueError:
        print("ERR-01: Vui long nhap so!")
        continue
    # CHECK-IN
    if choice == 1:
        plate = input("Nhap bien so: ").strip()
        while plate == "":
            print("ERR-02: Bien so khong duoc de trong!")
            plate = input("Nhap lai bien so: ").strip()
        duplicate = False
        for vehicle in parking_lot:
            if vehicle["plate"].lower() == plate.lower():
                duplicate = True
                break
        if duplicate:
            print("ERR-03: Bien so da ton tai!")
            continue
        while True:
            try:
                vehicle_type = int(input("Nhap loai xe (1-Xe may, 2-O to): "))
                if vehicle_type == 1 or vehicle_type == 2:
                    break
                print("ERR-04: Loai xe chi duoc la 1 hoac 2!")
            except ValueError:
                print("ERR-01: Vui long nhap so!")
        while True:
            try:
                entry_time = int(input("Nhap gio vao (0-23): "))
                if 0 <= entry_time <= 23:
                    break
                print("ERR-05: Gio phai tu 0 den 23!")
            except ValueError:
                print("ERR-01: Vui long nhap so!")
        if vehicle_type == 1:
            vehicle_name = "Xe may"
        else:
            vehicle_name = "O to"
        vehicle = {
            "id": next_id,
            "plate": plate,
            "type": vehicle_name,
            "entry_time": entry_time
        }
        parking_lot.append(vehicle)
        next_id += 1
        print("Check-in thanh cong!")
    # BAO CAO TON KHO
    elif choice == 2:
        if len(parking_lot) == 0:
            print("ERR-06: Bai xe dang trong!")
        else:
            print(f"\n{'ID':<5}|{'Bien So':<15}|{'Loai Xe':<12}|{'Gio Vao':<10}")
            print("-" * 50)
            for vehicle in parking_lot:
                print(f"{vehicle['id']:<5}|{vehicle['plate']:<15}|{vehicle['type']:<12}|{vehicle['entry_time']:<10}")
    # TIM KIEM XE
    elif choice == 3:
        plate = input("Nhap bien so can tim: ").strip()
        found = False
        for vehicle in parking_lot:
            if vehicle["plate"].lower() == plate.lower():
                print(vehicle)
                found = True
                break
        if found == False:
            print("ERR-04: Khong tim thay xe!")
    # CHECK-OUT
    elif choice == 4:
        plate = input("Nhap bien so can check-out: ").strip()
        found = False
        for vehicle in parking_lot:
            if vehicle["plate"].lower() == plate.lower():
                found = True
                while True:
                    try:
                        exit_time = int(input("Nhap gio ra (0-23): "))
                        if 0 <= exit_time <= 23:

                            if exit_time >= vehicle["entry_time"]:
                                break
                            else:
                                print("ERR-07: Gio ra phai >= gio vao!")
                        else:
                            print("ERR-05: Gio phai tu 0 den 23!")
                    except ValueError:
                        print("ERR-01: Vui long nhap so!")
                hours = exit_time - vehicle["entry_time"]
                if hours == 0:
                    hours = 1
                if vehicle["type"] == "Xe may":
                    fee = hours * 5000
                else:
                    fee = hours * 10000
                print("\n===== HOA DON =====")
                print("Bien so:", vehicle["plate"])
                print("Loai xe:", vehicle["type"])
                print("So gio gui:", hours)
                print("Phi gui xe:", fee, "VND")
                parking_lot.remove(vehicle)
                print("Check-out thanh cong!")
                break
        if found == False:
            print("ERR-04: Khong tim thay xe!")
    # THOAT
    elif choice == 5:
        print("Tam biet!")
        break
    else:
        print("ERR-08: Lua chon khong hop le!")