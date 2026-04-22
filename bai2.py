def chuan_hoa_ten(ho_ten):
    return " ".join(tu.capitalize() for tu in ho_ten.strip().split())

def sap_xep_theo_ten(danh_sach):
    return sorted(danh_sach, key=lambda x: x.split()[-1].lower())

def main():
    ds_khach_hang = [" nguYen vaN  an ", "tRAn tHi b", "  Phan van   Anh", "Le hoang  Cuong  "]
    
    # Bước 1: Chuẩn hóa
    ds_chuan_hoa = [chuan_hoa_ten(name) for name in ds_khach_hang]
    
    # Bước 2: Sắp xếp theo Tên
    ds_ket_qua = sap_xep_theo_ten(ds_chuan_hoa)
    
    for ten in ds_ket_qua:
        print(ten)

if __name__ == "__main__":
    main()