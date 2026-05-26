print("=== KIOSK TỰ PHỤC VỤ - VUI LÒNG NHẬP THÔNG TIN CHÍNH XÁC ===")

patient_name = input("Nhập họ và tên bệnh nhân (Ví dụ: Nguyễn Văn A): ").strip()

patient_age = int(input("Nhập tuổi bệnh nhân (Ví dụ: 25): "))

spo2_level = int(input("Nhập nồng độ oxy trong máu SpO2 (%) (Ví dụ: 96): "))

heart_rate = int(input("Nhập nhịp tim (nhịp/phút) (Ví dụ: 80): "))

has_insurance = input("Có thẻ BHYT không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): ").strip().lower()

if spo2_level < 90 or heart_rate > 120:
    triage_status = "ĐỎ (Cấp cứu khẩn cấp)"
elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_status = "VÀNG (Theo dõi sát)"
else:
    triage_status = "XANH (Khám thường)"
BASE_FEE = 500000

if patient_age < 6 or patient_age >= 80:
    advance_fee = 0
elif has_insurance == "yes":
    advance_fee = 250000
else:
    advance_fee = BASE_FEE
print("\n" + "="*55)
print("         PHIẾU KHÁM BỆNH ĐIỆN TỬ (MÃ SỐ ĐIỆN TỬ)")
print("="*55)
print(f" Họ và tên bệnh nhân : {patient_name}")
print(f" Tuổi                : {patient_age} tuổi")
print(f" Chỉ số sinh hiệu    : SpO2 {spo2_level}% - Nhịp tim {heart_rate} bpm")
print(f" Phân luồng y tế     : {triage_status}")
print(f" Tiền tạm ứng viện phí: {advance_fee:,.0f} VNĐ")
print("="*55)
print("(*) Vui lòng cầm phiếu này đến quầy hướng dẫn để được hỗ trợ.")
print("="*55)
print("\n" + "-"*20 + " SYSTEM DEBUG LOGS " + "-"*20)
print(f"Variable: 'patient_name'  | Type: {type(patient_name)}  | Value: '{patient_name}'")
print(f"Variable: 'patient_age'   | Type: {type(patient_age)}   | Value: {patient_age}")
print(f"Variable: 'spo2_level'    | Type: {type(spo2_level)}    | Value: {spo2_level}")
print(f"Variable: 'heart_rate'    | Type: {type(heart_rate)}    | Value: {heart_rate}")
print(f"Variable: 'has_insurance' | Type: {type(has_insurance)} | Value: '{has_insurance}'")
print(f"Variable: 'triage_status' | Type: {type(triage_status)} | Value: '{triage_status}'")
print(f"Variable: 'advance_fee'   | Type: {type(advance_fee)}   | Value: {advance_fee}")
print("-"*59)