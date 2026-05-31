# -*- coding: utf-8 -*-
"""
Thực hành OOP & Try/Except – Chiều Ngày 2
"""
import sys
import io

# Cấu hình hiển thị tiếng Việt trên Windows
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# ==========================================
# 1. TẠO BẢN THIẾT KẾ (CLASS)
# ==========================================
class CameraGiamSat:
    
    # Hàm khởi tạo (Chạy tự động ngay khi tạo ra thiết bị)
    def __init__(self, ten_camera, duong_dan_model):
        self.ten = ten_camera             # Thuộc tính: Tên của thiết bị này
        self.model_path = duong_dan_model # Thuộc tính: Đường dẫn file nhận diện
        self.trang_thai = "Đã tắt"        # Thuộc tính: Trạng thái mặc định
        
    # Phương thức (Hành động của thiết bị)
    def bat_nguon(self):
        self.trang_thai = "Đang hoạt động"
        print(f"[{self.ten}] 🟢 Đã bật nguồn thành công.")
        
    # Phương thức có sử dụng Try/Except để bắt lỗi rủi ro
    def tai_mo_hinh_nhan_dien(self):
        print(f"[{self.ten}] ⏳ Đang tải file nhận diện từ: {self.model_path}")
        
        try:
            # TRY: Thử mở file xem có tồn tại không
            # Ở đây chúng ta giả lập việc đọc một file cấu hình hoặc file weights
            with open(self.model_path, 'r') as file:
                du_lieu = file.read()
            print(f"[{self.ten}] ✅ Tải mô hình thành công!")
            
        except FileNotFoundError:
            # EXCEPT: Nếu KHÔNG tìm thấy file, chương trình không bị crash mà nhảy vào đây
            print(f"[{self.ten}] ❌ LỖI: Không tìm thấy file '{self.model_path}'. Vui lòng kiểm tra lại đường dẫn!")
            
        finally:
            # FINALLY: Luôn chạy dù có lỗi hay không
            print(f"[{self.ten}] ℹ️ Quá trình nạp mô hình kết thúc.\n")


# ==========================================
# 2. SỬ DỤNG BẢN THIẾT KẾ ĐỂ TẠO RA CÁC THỰC THỂ (OBJECTS)
# ==========================================
if __name__ == "__main__":
    print("=== HỆ THỐNG QUẢN LÝ THIẾT BỊ ===\n")
    
    # Tạo thiết bị 1: Đường dẫn file BỊ SAI (để test xem túi khí Try/Except có bung không)
    cam_sanh = CameraGiamSat(ten_camera="Camera Sảnh Chính", duong_dan_model="C:\\models\\yolo_sai_ten.pt")
    
    # Kích hoạt thiết bị 1
    cam_sanh.bat_nguon()
    cam_sanh.tai_mo_hinh_nhan_dien() # Hàm này sẽ phát hiện lỗi và báo ra màn hình
    
    # Hệ thống vẫn sống khỏe và tiếp tục chạy các dòng code bên dưới!
    print("🚀 Mặc dù Camera Sảnh lỗi file, hệ thống chính vẫn đang chạy bình thường!\n")
    
    # (Tùy chọn) Bạn có thể tạo thêm một thiết bị nữa với đường dẫn file có thật trên máy tính của bạn
    # cam_hanh_lang = CameraGiamSat("Camera Hành Lang", "duong_dan_file_co_that.txt")
    # cam_hanh_lang.tai_mo_hinh_nhan_dien()
