# 1. THU THẬP THÔNG TIN BỆNH NHÂN (INPUT DATA)

print("=== HỆ THỐNG KIOSK Y TẾ TỰ PHỤC VỤ ===")
print("Vui lòng nhập chính xác các thông tin dưới đây.\n")

# Thu thập Họ và tên
patient_name = input("Nhập họ và tên bệnh nhân (Ví dụ: Nguyen Van A): ")
while not patient_name:
    patient_name = input("[Lỗi] Họ tên không được để trống. Vui lòng nhập lại: ")

# Thu thập Tuổi
while True:
    try:
        patient_age = int(input("Nhập tuổi bệnh nhân (Ví dụ: 25): "))
        if patient_age < 0:
            print("[Lỗi] Tuổi không thể là số âm. Vui lòng nhập lại.")
            continue
        break
    except ValueError:
        print("[Lỗi] Định dạng tuổi không hợp lệ (Phải là một số nguyên). Vui lòng nhập lại.")

# Thu thập chỉ số SpO2
while True:
    try:
        spo2_level = int(input("Nhập nồng độ oxy trong máu - SpO2 % (Ví dụ: 95): "))
        if 0 <= spo2_level <= 100:
            break
        print("[Lỗi] Chỉ số SpO2 phải nằm trong khoảng từ 0 đến 100%. Vui lòng nhập lại.")
    except ValueError:
        print("[Lỗi] Định dạng SpO2 không hợp lệ (Phải là một số nguyên). Vui lòng nhập lại.")

# Thu thập chỉ số Nhịp tim
while True:
    try:
        heart_rate = int(input("Nhập nhịp tim - nhịp/phút (Ví dụ: 80): "))
        if heart_rate > 0:
            break
        print("[Lỗi] Nhịp tim phải lớn hơn 0. Vui lòng nhập lại.")
    except ValueError:
        print("[Lỗi] Định dạng nhịp tim không hợp lệ (Phải là một số nguyên). Vui lòng nhập lại.")

# Thu thập thông tin Bảo hiểm y tế
while True:
    has_insurance = input("Bạn có thẻ BHYT không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): ")
    if has_insurance in ['yes', 'no']:
        break
    print("[Lỗi] Lựa chọn không hợp lệ! Bạn chỉ được gõ đúng chữ 'yes' hoặc 'no'.")


# 2. QUY TẮC PHÂN LUỒNG Y KHOA (TRIAGE LOGIC)

if spo2_level < 90 or heart_rate > 120:
    triage_status = "ĐỎ (Cấp cứu khẩn hoàn toàn)"
elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_status = "VÀNG (Theo dõi sát)"
else:
    triage_status = "XANH (Khám thường)"

# 3. QUY TẮC TÍNH TẠM ỨNG VIỆN PHÍ
BASE_FEE = 500000

if patient_age < 6 or patient_age >= 80:
    calculated_fee = 0  
elif has_insurance == "yes":
    calculated_fee = int(BASE_FEE * 0.5)
else:
    calculated_fee = BASE_FEE 

# 4. XUẤT KẾT QUẢ
print("\n")
print("PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print(f"Bệnh nhân: {patient_name.upper()}")
print(f"Tuổi:      {patient_age}")
print(f"Phân luồng y khoa: {triage_status}")
print(f"Tạm ứng viện phí:  {calculated_fee:,} VNĐ")

print("\n")
print("LOG HỆ THỐNG (DEBUG INFO)")
print(f"patient_name : {patient_name} -> {type(patient_name)}")
print(f"patient_age  : {patient_age} -> {type(patient_age)}")
print(f"spo2_level   : {spo2_level} -> {type(spo2_level)}")
print(f"heart_rate   : {heart_rate} -> {type(heart_rate)}")
print(f"has_insurance: {has_insurance} -> {type(has_insurance)}")
print(f"triage_status: {triage_status} -> {type(triage_status)}")
print(f"calculated_fee: {calculated_fee} -> {type(calculated_fee)}")