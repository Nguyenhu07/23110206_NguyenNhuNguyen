import random
import os

def doc_ky_luc(ten_file="ky_luc.txt"):
    if not os.path.exists(ten_file):
        return None
    try:
        with open(ten_file, "r") as f:
            return int(f.read().strip())
    except:
        return None

def luu_ky_luc(so_lan, ten_file="ky_luc.txt"):
    cu = doc_ky_luc(ten_file)
    if cu is None or so_lan < cu:
        with open(ten_file, "w") as f:
            f.write(str(so_lan))
        return True
    return False

def lay_goi_y_khoang(so_bi_mat):
    # Tạo một khoảng ngẫu nhiên chứa số bí mật để gợi ý
    duoi = max(1, so_bi_mat - random.randint(5, 15))
    tren = min(100, so_bi_mat + random.randint(5, 15))
    return f"Gợi ý thêm: Số này nằm trong khoảng từ {duoi} đến {tren}."

def choi_game():
    so_bi_mat = random.randint(1, 100)
    so_luot_choi = 7
    ky_luc = doc_ky_luc()
    
    print(f"--- TRÒ CHƠI ĐOÁN SỐ (1-100) ---")
    print(f"Kỷ lục hiện tại: {ky_luc if ky_luc else 'Chưa có'}")
    
    # Gợi ý 1: Chẵn hay Lẻ
    print(f"Gợi ý ban đầu: Đây là một số {'CHẴN' if so_bi_mat % 2 == 0 else 'LẺ'}.")
    
    for luot in range(1, so_luot_choi + 1):
        # Gợi ý 2: Xuất hiện nếu sau 3 lượt vẫn chưa trúng
        if luot == 4:
            print(f"\n[!] {lay_goi_y_khoang(so_bi_mat)}")

        try:
            doan = int(input(f"\nLượt {luot}/{so_luot_choi}: "))
            
            if doan == so_bi_mat:
                print(f"Chúc mừng! Bạn đoán đúng số {so_bi_mat} ở lượt thứ {luot}.")
                if luu_ky_luc(luot):
                    print("BẠN ĐÃ LẬP KỶ LỤC MỚI!")
                return
            
            print("Số cần tìm LỚN HƠN" if doan < so_bi_mat else "Số cần tìm NHỎ HƠN")
                
        except ValueError:
            print("Lỗi: Nhập số nguyên từ 1-100.")

    print(f"\nBạn đã hết lượt. Số bí mật là: {so_bi_mat}")

if __name__ == "__main__":
    while True:
        choi_game()
        if input("\nBạn muốn phục thù không? (Yes/No): ").lower() != 'c':
            break
        print("\n" + "="*40 + "\n")