print("--- HỆ THÔNG NHẬP THÔNG TIN BỆNH NHÂN")

patient_code = input("Vui lòng nhập mã bệnh nhân: ")

patient_temper = float(input("Vui lòng nhập nhiệt độ cơ thể: "))

heart_Temper =  int(input("Vui lòng nhập nhịp tim: "))

print("--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")

print("Mã bệnh nhân:", patient_code)
print(f"Nhiệt độ cơ thể: {patient_temper} độ C")
print("=> Kiểu dữ liệu hệ thống đang ghi nhận:", type(patient_temper))
print(f"Nhịp tim: {heart_Temper} Nhịp/phút")
print("=> Kiểu dữ liệu hệ thống ghi nhận: ", type(heart_Temper))

print("----------------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối")