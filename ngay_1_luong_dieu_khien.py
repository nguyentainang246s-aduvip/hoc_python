# ==============================================================================
# HỌC PYTHON - NGÀY 1: NỀN TẢNG & CẤU TRÚC DỮ LIỆU
# Buổi sáng: Luồng điều khiển cơ bản (Control Flow)
#
# Bài thực hành: Mô phỏng đọc tín hiệu từ cảm biến nhiệt độ thời gian thực
# và đưa ra cảnh báo khi nhiệt độ vượt ngưỡng an toàn.
# ==============================================================================

import time
import random
import sys
import io

# Cấu hình stdout sử dụng UTF-8 để in tiếng Việt có dấu trên Windows không bị lỗi
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def main():
    # -------------------------------------------------------------------------
    # 1. KHAI BÁO BIẾN & KIỂU DỮ LIỆU (Variables & Data Types)
    # -------------------------------------------------------------------------
    sensor_name = "Cảm biến Nhiệt độ Phòng Máy chủ (Server Room Temp)"  # Kiểu chuỗi (String - str)
    threshold_temp = 38.0                                             # Kiểu số thực (Float - float)
    normal_reading_count = 0                                          # Kiểu số nguyên (Integer - int)
    warning_active = False                                            # Kiểu Boolean (bool)

    print("=" * 60)
    print(f"BẮT ĐẦU GIÁM SÁT: {sensor_name}")
    print(f"Ngưỡng cảnh báo nguy hiểm: {threshold_temp}°C")
    print("=" * 60)
    print("Nhấn Ctrl + C trong Terminal để dừng chương trình bất kỳ lúc nào.\n")
    
    # -------------------------------------------------------------------------
    # 2. VÒNG LẶP WHILE MÔ PHỎNG ĐỌC LIÊN TỤC (While Loop for Simulation)
    # -------------------------------------------------------------------------
    loop_count = 0
    max_loops = 5  # Giới hạn 5 lần đọc để chạy thử nghiệm nhanh chóng
    
    while loop_count < max_loops:
        loop_count += 1
        
        # Mô phỏng đọc giá trị từ cảm biến (sinh ngẫu nhiên từ 30.0 đến 42.0 độ C)
        # làm tròn đến 1 chữ số thập phân
        current_temp = round(random.uniform(30.0, 42.0), 1)
        
        print(f"[Lần đọc #{loop_count:02d}] Nhiệt độ đo được: {current_temp}°C")
        
        # -------------------------------------------------------------------------
        # 3. IF / ELSE CẢNH BÁO KHI VƯỢT NGƯỠNG (Branching Logic)
        # -------------------------------------------------------------------------
        if current_temp > threshold_temp:
            # Nếu nhiệt độ vượt ngưỡng
            warning_active = True
            print(f"   ⚠️  CẢNH BÁO NGUY HIỂM: Nhiệt độ vượt ngưỡng an toàn ({current_temp}°C > {threshold_temp}°C)!")
            print("   🚨 Đang kích hoạt hệ thống làm mát khẩn cấp...")
        else:
            # Nếu nhiệt độ an toàn
            warning_active = False
            normal_reading_count += 1
            print("   ✅ Hệ thống hoạt động bình thường. Nhiệt độ an toàn.")
            
        # Xuất trạng thái hiện tại của cờ cảnh báo (Boolean)
        print(f"   Trạng thái cảnh báo (Warning Status): {warning_active}\n")
        
        # Tạm dừng 1 giây trước lần đọc tiếp theo để mô phỏng thời gian thực
        time.sleep(1)

    # -------------------------------------------------------------------------
    # Kết thúc vòng lặp - Báo cáo tổng quan
    # -------------------------------------------------------------------------
    print("=" * 60)
    print("HOÀN THÀNH CHƯƠNG TRÌNH MÔ PHỎNG")
    print(f"Tổng số lần đọc: {loop_count}")
    print(f"Số lần an toàn: {normal_reading_count}")
    print(f"Số lần vượt ngưỡng: {loop_count - normal_reading_count}")
    print("=" * 60)

if __name__ == "__main__":
    main()
