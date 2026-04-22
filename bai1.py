def nhap_danh_sach_hang():
    """Hàm xử lý việc nhập dữ liệu từ bàn phím."""
    danh_sach = []
    print("--- Nhập danh sách món hàng (Gõ 'exit' để dừng) ---")
    
    while True:
        ten = input("Nhập tên món hàng: ").strip()
        if ten.lower() == 'exit':
            break
            
        try:
            gia = float(input(f"Nhập giá tiền cho '{ten}': "))
            danh_sach.append({"ten": ten, "gia": gia})
        except ValueError:
            print("Lỗi: Giá tiền phải là một con số. Vui lòng nhập lại món này.")
            
    return danh_sach

def xu_ly_du_lieu(danh_sach):
    """Tính tổng tiền và tìm món hàng đắt nhất."""
    if not danh_sach:
        return 0, None

    tong_tien = sum(item['gia'] for item in danh_sach)
    mon_dat_nhat = max(danh_sach, key=lambda x: x['gia'])
    
    return tong_tien, mon_dat_nhat

def xuat_file(danh_sach, tong_tien, mon_dat_nhat, ten_file="ket_qua.txt"):
    """Ghi kết quả ra file .txt."""
    try:
        with open(ten_file, "w", encoding="utf-8") as f:
            f.write("--- DANH SÁCH MÓN HÀNG ---\n")
            for item in danh_sach:
                f.write(f"- {item['ten']}: {item['gia']:,} VND\n")
            
            f.write("-" * 30 + "\n")
            f.write(f"Tổng số tiền: {tong_tien:,} VND\n")
            if mon_dat_nhat:
                f.write(f"Món hàng đắt nhất: {mon_dat_nhat['ten']} ({mon_dat_nhat['gia']:,} VND)\n")
        
        print(f"\nĐã xuất kết quả thành công ra file '{ten_file}'")
    except Exception as e:
        print(f"Có lỗi khi ghi file: {e}")

def main():
    # 1. Nhập dữ liệu
    ds_hang = nhap_danh_sach_hang()
    
    if ds_hang:
        # 2. Xử lý
        tong, dat_nhat = xu_ly_du_lieu(ds_hang)
        
        # 3. Xuất kết quả ra file
        xuat_file(ds_hang, tong, dat_nhat)
    else:
        print("Danh sách trống, không có dữ liệu để xử lý.")

if __name__ == "__main__":
    main()