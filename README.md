# 🐍 Lộ Trình Học Python Cơ Bản Đến Thực Chiến (2 Ngày)

Chào mừng bạn đến với kho lưu trữ mã nguồn **Học Python**. Đây là bộ tài liệu thực hành được thiết kế theo lộ trình **2 ngày học cấp tốc**, kết hợp lý thuyết nền tảng với các bài toán mô phỏng thực tế (như hệ thống giám sát camera, cảm biến nhiệt độ phòng máy chủ).

---

## 🎯 Mục Tiêu Lộ Trình

*   **Nắm vững cú pháp cơ bản:** Biến, kiểu dữ liệu, cấu trúc rẽ nhánh, vòng lặp.
*   **Làm chủ cấu trúc dữ liệu:** Phân biệt và ứng dụng linh hoạt `list`, `tuple`, `dict`, `set`.
*   **Tư duy lập trình hàm:** Viết hàm tái sử dụng (`def`), lập trình hàm nâng cao với `lambda`, `map`, `filter`.
*   **Lập trình hướng đối tượng (OOP) & Xử lý lỗi:** Định nghĩa lớp (`class`), quản lý trạng thái đối tượng và viết code an toàn với `try-except-finally`.

---

## 🗂️ Cấu Trúc Thư Mục & Nội Dung Học Tập

Dưới đây là sơ đồ các bài thực hành theo thứ tự lộ trình học tập:

```text
hoc_python/
│
├── 📅 Ngày 1: Nền Tảng & Cấu Trúc Dữ Liệu
│   ├── ☀️ Sáng: ngay_1_luong_dieu_khien.py   --> Biến, If/Else, Vòng lặp While, Mô phỏng cảm biến
│   └── 🌙 Chiều: cau_truc_du_lieu.py          --> Thực hành List, Tuple, Dictionary, Set & Duyệt dữ liệu
│
└── 📅 Ngày 2: Lập Trình Hàm, OOP & Xử Lý Ngoại Lệ
    ├── ☀️ Sáng: thuc_hanh_ham.py             --> Hàm def, Lambda, Map, Filter trong xử lý dữ liệu camera
    └── 🌙 Chiều: thuc_hanh_oop.py            --> Xây dựng Class, quản lý thiết bị, xử lý lỗi với Try/Except
```

---

## 📘 Chi Tiết Từng Bài Học

### 1. Ngày 1 (Sáng) - Luồng Điều Khiển & Biến
*   **File:** [`ngay_1_luong_dieu_khien.py`](file:///c:/Users/Admin/Downloads/hoc_python/ngay_1_luong_dieu_khien.py)
*   **Nội dung trọng tâm:**
    *   Khai báo biến và các kiểu dữ liệu cơ bản: Chuỗi (`str`), số thực (`float`), số nguyên (`int`), luận lý (`bool`).
    *   Mô phỏng đọc dữ liệu thời gian thực từ cảm biến nhiệt độ phòng máy chủ bằng thư viện `random` và `time`.
    *   Sử dụng cấu trúc rẽ nhánh `if / else` để đưa ra cảnh báo khẩn cấp và kích hoạt hệ thống làm mát khi nhiệt độ vượt ngưỡng an toàn ($38^\circ C$).
    *   Kiểm soát luồng lặp bằng vòng lặp `while`.
*   **Cách chạy thử nghiệm:**
    ```bash
    python ngay_1_luong_dieu_khien.py
    ```

---

### 2. Ngày 1 (Chiều) - Cấu Trúc Dữ Liệu
*   **File:** [`cau_truc_du_lieu.py`](file:///c:/Users/Admin/Downloads/hoc_python/cau_truc_du_lieu.py)
*   **Nội dung trọng tâm:**
    *   **List (Danh sách - Mutable):** Có thể chỉnh sửa, thêm/bớt phần tử. Ứng dụng quản lý danh sách các đối tượng nhận diện được từ camera giám sát (`objects_detected`).
    *   **Tuple (Bộ dữ liệu - Immutable):** Không thể thay đổi sau khi tạo. Dùng cho các giá trị cố định như kích thước ảnh đầu vào (`image_size = (640, 640)`).
    *   **Dictionary (Từ điển):** Lưu trữ cặp `key-value` phục vụ cấu hình hệ thống (bản đồ nhãn nhị phân `label_map` của mô hình AI).
    *   **Set (Tập hợp - Unique):** Tự động loại bỏ các phần tử trùng lặp. Ứng dụng để lọc các tín hiệu trùng lặp thu được từ cảm biến (`unique_results`).
*   **Cách chạy thử nghiệm:**
    ```bash
    python cau_truc_du_lieu.py
    ```

---

### 3. Ngày 2 (Sáng) - Lập Trình Hàm (Functional Programming)
*   **File:** [`thuc_hanh_ham.py`](file:///c:/Users/Admin/Downloads/hoc_python/thuc_hanh_ham.py)
*   **Nội dung trọng tâm:**
    *   Định nghĩa hàm tái sử dụng bằng từ khóa `def` để kiểm tra trạng thái lỗi toàn hệ thống.
    *   **Lambda (Hàm ẩn danh):** Viết nhanh các logic tính toán ngắn trên một dòng.
    *   **Map:** Biến đổi hàng loạt giá trị trong danh sách (phóng to kích thước vật thể lên 1.5 lần).
    *   **Filter:** Lọc các phần tử thỏa mãn điều kiện mong muốn (chỉ lọc ra những mức độ khói nguy hiểm lớn hơn 0.5 từ luồng dữ liệu camera).
*   **Cách chạy thử nghiệm:**
    ```bash
    python thuc_hanh_ham.py
    ```

---

### 4. Ngày 2 (Chiều) - Lập Trình Hướng Đối Tượng (OOP) & Xử Lý Lỗi
*   **File:** [`thuc_hanh_oop.py`](file:///c:/Users/Admin/Downloads/hoc_python/thuc_hanh_oop.py)
*   **Nội dung trọng tâm:**
    *   **Lập trình hướng đối tượng (OOP):** Xây dựng lớp `CameraGiamSat` đại diện cho các thiết bị phần cứng thực tế. Tự động khởi tạo trạng thái ban đầu bằng phương thức đặc biệt `__init__`.
    *   Quản lý các thuộc tính (tên thiết bị, đường dẫn mô hình AI, trạng thái hoạt động) và hành vi (bật nguồn, nạp mô hình nhận diện).
    *   **Xử lý ngoại lệ (Try/Except/Finally):** Kỹ thuật bắt lỗi cực kỳ quan trọng khi tương tác với file hệ thống hoặc thiết bị ngoại vi. Bảo vệ hệ thống chính không bị sập (crash) ngay cả khi một số camera bị lỗi mất file weights.
*   **Cách chạy thử nghiệm:**
    ```bash
    python thuc_hanh_oop.py
    ```

---

## 🛠️ Hướng Dẫn Cấu Hình & Chạy Chương Trình

### 1. Chuẩn bị môi trường
Hãy đảm bảo bạn đã cài đặt Python 3.x trên máy tính của mình. Để kiểm tra, mở terminal và gõ:
```bash
python --version
```

### 2. Xử lý lỗi hiển thị Tiếng Việt trên Windows Terminal
Tất cả các file mã nguồn đều được cấu hình tự động chuyển đổi mã hóa đầu ra `sys.stdout` sang **UTF-8** khi chạy trên Windows.
Tuy nhiên, nếu terminal của bạn vẫn hiển thị các ký tự lạ hoặc lỗi font chữ tiếng Việt, hãy chạy lệnh sau trong PowerShell hoặc Command Prompt trước khi thực thi file Python:

*   **Trong Command Prompt (cmd):**
    ```cmd
    chcp 65001
    ```
*   **Trong PowerShell:**
    ```powershell
    [Console]::OutputEncoding = [System.Text.Encoding]::UTF8
    ```

---

## 💡 Lời Khuyên Khi Học Tập

1.  **Chạy thử & Thay đổi tham số:** Đừng chỉ đọc code! Hãy mở các file `.py`, thay đổi các biến số như `threshold_temp` trong Ngày 1, hoặc thêm các nhãn mới trong Ngày 2 để xem chương trình phản ứng như thế nào.
2.  **Đọc kỹ các chú thích (Comments):** Trong mỗi file mã nguồn đều có những dòng giải thích cực kỳ chi tiết bằng tiếng Việt giúp bạn hiểu sâu sắc lý do tại sao dòng code đó lại được viết như vậy.
3.  **Tự thử thách bản thân:** Hãy thử viết thêm một phương thức mới trong `thuc_hanh_oop.py` (ví dụ: phương thức `chup_anh()` hoặc `tat_nguon()`) để tự rèn luyện tư duy OOP.

Chúc bạn có những giờ phút học lập trình Python thật thú vị và bổ ích! 🚀
