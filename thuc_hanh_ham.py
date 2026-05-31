# -*- coding: utf-8 -*-
"""
Thực hành Lập trình hàm – Sáng Ngày 2
Mục tiêu: Thành thạo def, lambda, map, filter
"""

import sys
import io

# Cấu hình stdout sử dụng UTF-8 để in tiếng Việt có dấu trên Windows không bị lỗi
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# 1. Định nghĩa hàm kiểm tra trạng thái bằng def
def kiem_tra_canh_bao(so_luong_loi):
    if so_luong_loi > 0:
        return "⚠️ HỆ THỐNG CÓ LỖI!"
    return "✅ Hệ thống hoạt động bình thường."


# Chốt chặn an toàn
if __name__ == "__main__":
    
    # 2. Giả lập danh sách kích thước các vật thể bắt được (width)
    original_widths = [100, 150, 200, 300]
    
    # Bài toán: Phóng to tất cả các kích thước này lên 1.5 lần
    # Dùng map() kết hợp lambda để xử lý nhanh trên băng chuyền
    scaled_widths = list(map(lambda w: w * 1.5, original_widths))
    
    
    # 3. Giả lập danh sách các mức độ khói đo được từ camera (từ 0.0 đến 1.0)
    raw_smoke_levels = [0.12, 0.65, 0.05, 0.82, 0.45]
    
    # Bài toán: Chỉ lọc ra những mức độ khói nguy hiểm (lớn hơn 0.5)
    danger_smoke_levels = list(filter(lambda level: level > 0.5, raw_smoke_levels))
    
    
    # ==== IN KẾT QUẢ IN RA MÀN HÌNH ====
    print("=== KẾT QUẢ XỬ LÝ DỮ LIỆU BẰNG HÀM ===")
    print(f"Kích thước gốc: {original_widths}")
    print(f"Kích thước sau khi phóng to (Map): {scaled_widths}")
    print(f"Các mức độ khói nguy hiểm vượt ngưỡng (Filter): {danger_smoke_levels}")
    
    # Gọi hàm def để kiểm tra tình trạng nguy hiểm dựa trên độ dài danh sách lỗi
    tinh_trang = kiem_tra_canh_bao(len(danger_smoke_levels))
    print(f"\nKết luận: {tinh_trang}")
