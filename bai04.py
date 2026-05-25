# 1. PHÂN TÍCH VÀ ĐỀ XUẤT GIẢI PHÁP

# Phân tích Input/Output
# - Input: 
#   + Mã bệnh nhân: Chuỗi ký tự.
#   + Nhiệt độ cơ thể: Chuỗi số thực nhận từ bàn phím và cần chuyển sang kiểu số thực.
#   + Nhịp tim: Chuỗi số nguyên nhận từ bàn phím và cần chuyển sang kiểu số nguyên.
# - Output: In ra thông tin kèm theo kiểm tra kiểu dữ liệu để chứng minh đã ép kiểu thành công.

# Đề xuất các giải pháp ép kiểu
# Để giải quyết bài toán này, mình có thể dùng 2 cách:
# Cách 1: Ép kiểu gián tiếp bằng biến trung gian. Nhập dữ liệu dạng chuỗi riêng, rồi tạo biến mới để ép kiểu sau.
# + Số lượng biến cần dùng: Tốn gấp đôi số biến do phải tạo thêm biến mới để lưu kết quả ép kiểu.
# + Độ ngắn gọn của code: Dài dòng, phải viết nhiều dòng lệnh hơn.
# + Khả năng dễ debug: Khá tốt vì có thể in ra xem dữ liệu lỗi ở bước nhập hay bước ép kiểu.
# Cách 2: Ép kiểu trực tiếp bằng cách lồng hàm. Bọc trực tiếp hàm float và int ra ngoài hàm input.
# + Số lượng biến cần dùng: Tối ưu bộ nhớ, chỉ dùng đúng 3 biến để lưu dữ liệu sau cùng.
# + Độ ngắn gọn của code: Ngắn gọn, viết gộp luôn trên một dòng lệnh.
# + Khả năng dễ debug: Khó tách biệt hơn nếu người dùng nhập sai định dạng ngay từ đầu.

# Chốt lựa chọn: Chọn cách 2 vì môi trường phòng cấp cứu yêu cầu code chạy nhanh, tối ưu tài nguyên và ngắn gọn để dễ bảo trì, tránh rác bộ nhớ.


# 2. TRIỂN KHAI CODE PYTHON

# Nhập dữ liệu đầu vào và ép kiểu trực tiếp theo giải pháp đã chọn
patient_id = input("Mã bệnh nhân: ")
temperature = float(input("Nhiệt độ cơ thể: "))  # Ép kiểu sang float ngay khi nhập
heart_rate = int(input("Nhịp tim: "))            # Ép kiểu sang int ngay khi nhập

# --- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---
print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print("Mã bệnh nhân:", patient_id)
print("Nhiệt độ cơ thể:", temperature, "độ C")
print(" => Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))
print("Nhịp tim:", heart_rate, "nhịp/phút")
print(" => Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))
print("---------------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")