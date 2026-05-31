# -*- coding: utf-8 -*-
"""Data Structure Practice – Afternoon Session

Giải thích nhanh:
- **list** : có thể thay đổi (add/remove), dùng cho danh sách đối tượng.
- **tuple** : không thể thay đổi, dùng cho dữ liệu cố định như kích thước ảnh.
- **dict** : lưu cặp key→value, ở đây dùng để lưu cấu hình mô hình (nhãn).
- **set** : tập hợp không lặp, dùng để lọc tín hiệu trùng.

Chương trình tạo các cấu trúc trên, rồi dùng vòng for duyệt dict và in ra.
"""

# 1. List – mutable (có thể thay đổi)
objects_detected = ["person", "car", "fire"]  # danh sách các đối tượng nhận diện
objects_detected.append("smoke")  # thêm một đối tượng mới

# 2. Tuple – immutable (không thể thay đổi)
image_size = (640, 640)  # kích thước ảnh cố định, không thay đổi
# image_size[0] = 800  # <-- sẽ gây lỗi TypeError nếu bỏ chú thích

# 3. Dictionary – lưu cấu hình hệ thống (nhãn)
label_map = {
    0: "fire",
    1: "smoke",
    2: "person",
    3: "car",
}

# 4. Set – lọc các tín hiệu trùng lặp (ví dụ: các nhãn đã phát hiện)
# Giả sử chúng ta nhận được một danh sách kết quả thô có trùng lặp
raw_results = [0, 1, 0, 2, 2, 3, 1]
unique_results = set(raw_results)  # tự động loại bỏ trùng lặp

# ==== Thực hành: duyệt dict và in ra các thông số ==== 
print("=== Cấu hình mô hình (label_map) ===")
for label_id, label_name in label_map.items():
    print(f"Label {label_id}: {label_name}")

print("\n=== Danh sách đối tượng đã phát hiện (list) ===")
print(objects_detected)

print("\n=== Kích thước ảnh (tuple) ===")
print(f"Width: {image_size[0]}, Height: {image_size[1]}")

print("\n=== Kết quả duy nhất sau khi lọc trùng (set) ===")
print(unique_results)

if __name__ == "__main__":
    # Khi chạy trực tiếp, chương trình sẽ in ra các thông tin trên
    pass
