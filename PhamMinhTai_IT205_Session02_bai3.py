print("--- HỆ THỐNG PHÂN LUỒNG BỆNH NHÂN ---")

ho_ten = input("Nhập họ tên bệnh nhân: ").strip()

if ho_ten == "":
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    tuoi = int(input("Nhập tuổi bệnh nhân: "))
    
    if tuoi < 0 or tuoi > 150:
        print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    else:
        if tuoi < 6:
            phan_luong = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
        elif tuoi >= 80:
            phan_luong = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
        else:
            phan_luong = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
        
        print("\n--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
        print(f"Họ tên: {ho_ten}")
        print(f"Tuổi: {tuoi}")
        print(f"Phân luồng: {phan_luong}")