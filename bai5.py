import matplotlib.pyplot as plt

def tinh_doanh_thu(ban_hang, bang_gia):
    """Tính doanh thu chi tiết và tổng doanh thu."""
    bao_cao = {}
    tong_cong = 0
    
    for san_pham, so_luong in ban_hang.items():
        # Lấy giá từ bảng giá, nếu không có mặc định là 0
        gia = bang_gia.get(san_pham, 0)
        doanh_thu = so_luong * gia
        bao_cao[san_pham] = doanh_thu
        tong_cong += doanh_thu
        
    return bao_cao, tong_cong

def ve_bieu_do_doanh_so(ban_hang):
    """Vẽ biểu đồ cột trực quan hóa số lượng đã bán."""
    ten_sp = list(ban_hang.keys())
    so_luong = list(ban_hang.values())

    # Cấu hình biểu đồ
    plt.figure(figsize=(10, 6))
    bars = plt.bar(ten_sp, so_luong, color=['#3498db', '#2ecc71', '#e74c3c'])
    
    # Tinh chỉnh tiêu đề và nhãn
    plt.title('BÁO CÁO SỐ LƯỢNG SẢN PHẨM BÁN RA', fontsize=14, fontweight='bold')
    plt.xlabel('Tên sản phẩm', fontsize=12)
    plt.ylabel('Số lượng (Đơn vị)', fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # Hiển thị số liệu cụ thể trên đầu mỗi cột
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.5, yval, ha='center', va='bottom')

    plt.show()

def main():
    # 1. Dữ liệu đầu vào
    du_lieu_ban_hang = {'Laptop': 10, 'Mouse': 50, 'Keyboard': 30}
    bang_gia = {
        'Laptop': 15000000, 
        'Mouse': 250000, 
        'Keyboard': 600000
    }

    # 2. Xử lý tính toán
    doanh_thu_tung_mon, tong_doanh_thu = tinh_doanh_thu(du_lieu_ban_hang, bang_gia)

    # 3. Xuất báo cáo văn bản (Logic in ấn sạch sẽ)
    print(f"{'Sản phẩm':<15} | {'Số lượng':<10} | {'Doanh thu (VND)':<15}")
    print("-" * 45)
    for sp, sl in du_lieu_ban_hang.items():
        dt = doanh_thu_tung_mon[sp]
        print(f"{sp:<15} | {sl:<10} | {dt:>15,}")
    print("-" * 45)
    print(f"TỔNG DOANH THU: {tong_doanh_thu:>25,} VND")

    # 4. Trực quan hóa dữ liệu
    ve_bieu_do_doanh_so(du_lieu_ban_hang)

if __name__ == "__main__":
    main()