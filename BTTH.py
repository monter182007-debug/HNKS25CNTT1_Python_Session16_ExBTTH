# Du lieu ban dâu
blood_inventory = [
    "BL001|Nguyen Van A|O+|250|31/12/2026",
    "BL002|Tran Thi B|A-|350|15/11/2026",
    "BL003|Le Van C|AB+|250|20/10/2026"
]
# Ham Chuc Nang 1
def display_inventory(inventory):
    print("\n--- DANH SÁCH KHO MÁU ---")
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return
        
    print(f"{'Mã Túi':<6} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | {'Ngày Hết Hạn'}")
    print("-" * 65)
    
    total_volume = 0
    for blood in inventory:
        info = blood.split("|")
        bag_id = info[0]
        donor_name = info[1]
        blood_type = info[2]
        if info[3].isdigit():
            volume = int(info[3])
        else:
            volume = 0
        expiry_date = info[4]
        
        total_volume = total_volume + volume
        print(f"{bag_id:<6} | {donor_name:<16} | {blood_type:<8} | {volume:<5} ml | {expiry_date}")
        
    print("-" * 65)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


# Ham CHUC NANG 2
def add_blood_bag(inventory):
    print("--- NHẬP TÚI MÁU MỚI ---")
    # Kiem tra ma ID
    while True:
        bag_id_input = input("Nhap ma tui mau moi: ")
        bag_id=bag_id_input.strip().upper()
        if not bag_id:
            print("Lỗi: Mã túi máu không được để trống!")
            continue
        is_exist = False
        for blood in inventory:
            if blood.split("|")[0] == bag_id:
                is_exist=True
                break
        if is_exist:
            print("Lỗi: Mã túi máu BL001 đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break

    # Kiem tra ten
    donor_name_input = input("Nhập tên người hiến: ").strip()
    if donor_name_input == "":
        print("Lỗi: Tên người hiến không được để trống!")
        return
    donor_name = " ".join(donor_name_input.split()).title()
    # Nhom mau
    blood_type_input = input("Nhập nhóm máu: ").strip()
    blood_type = blood_type_input.upper()
    # The tich
    while True:
        volume_str = input("Nhập thể tích (ml): ").strip()
        if not volume_str.isdigit():
            print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
            continue
        volume = int(volume_str)
        if volume <= 0:
            print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
            continue
        break
    # Ngay thang
    expiry_date = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()
    if expiry_date == "":
        print("Lỗi: Ngày hết hạn không được để trống!")
        return
    # Them ket qua
    blood_info_list = [bag_id, donor_name, blood_type, str(volume), expiry_date]
    new_bag_str = "|".join(blood_info_list)
    
    inventory.append(new_bag_str)
    print(f"Thành công: Đã nhập túi máu {bag_id} vào kho!")

# Ham chuc nang 3
def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    while True:
        search_input = input("Nhap ma tui mau can cap nhat: ")
        search_id = search_input.strip().upper()

        if not search_id:
            print("Lỗi: Mã túi máu không được để trống!")
            continue

        found_bag = None
        found_index = -1
        for index in range(len(inventory)):
            if inventory[index].split("|")[0] == search_id:
                found_bag=inventory[index]
                found_index=index
                break
        if found_bag is None:
            print(f"Lỗi: Không tìm thấy túi máu {search_id} trong kho!")
            continue

        new_expiry = input("Nhập ngày hết hạn mới (DD/MM/YYYY): ").strip()
        if new_expiry == "":
            print("Lỗi: Ngày hết hạn không được để trống!")
            return
        
        info = found_bag.split("|")
        info[4]=new_expiry
        inventory[found_index] = "|".join(info)
        print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {search_id}!")

# Ham in chuc nang 4
def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    if not inventory:
        print("Kho máu trống, không thể xuất!")
        return
        
    search_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    
    target_bag = None
    for blood in inventory:
        if blood.split("|")[0] == search_id:
            target_bag = blood
            break
            
    if target_bag is None:
        print(f"Lỗi: Không tìm thấy túi máu {search_id} trong kho!")
    else:
        inventory.remove(target_bag)
        print(f"Thành công: Đã xuất túi máu {search_id} khỏi kho!")
# Ham In Menu
def main():
    while True:
        print("=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình ")
        print("=========================================")

        choice = input("Nhap vao lua chon cua ban(1-5): ")
        if choice =="1":
            display_inventory(blood_inventory)
        elif choice == "2":
            add_blood_bag(blood_inventory)
        elif choice == "3":
            update_expiry(blood_inventory)
        elif choice == "4":
            remove_blood_bag(blood_inventory)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
main()
