def c_to_f(celsius):
    return (celsius * 9/5) + 32

def f_to_c(fahrenheit):
    return (fahrenheit - 32) * 5/9

def usd_to_vnd(usd, ty_gia):
    return usd * ty_gia

def main():
    while True:
        print("\n" + "="*30)
        print("   ỨNG DỤNG CHUYỂN ĐỔI")
        print("="*30)
        print("1. Độ C sang độ F")
        print("2. Độ F sang độ C")
        print("3. USD sang VND")
        print("4. Thoát")
        
        chon = input("\nChọn chức năng (1-4): ")
        
        if chon == '4':
            break
            
        print("-" * 30) # Đường kẻ tách biệt phần nhập liệu
        try:
            if chon == '1':
                c = float(input("Nhập độ C: "))
                print(f"==> Kết quả: {c}°C = {c_to_f(c):.2f}°F")
            
            elif chon == '2':
                f = float(input("Nhập độ F: "))
                print(f"==> Kết quả: {f}°F = {f_to_c(f):.2f}°C")
                
            elif chon == '3':
                usd = float(input("Nhập số tiền USD: "))
                ty_gia = float(input("Nhập tỷ giá (VND/USD): "))
                print(f"==> Kết quả: {usd}$ = {usd_to_vnd(usd, ty_gia):,.0f} VND")
            
            else:
                print("Lựa chọn không hợp lệ.")
                
        except ValueError:
            print("Lỗi: Vui lòng chỉ nhập số.")

        print("-" * 30)
        input("Nhấn Enter để quay lại menu...") # Tạo khoảng nghỉ để xem kết quả

if __name__ == "__main__":
    main()