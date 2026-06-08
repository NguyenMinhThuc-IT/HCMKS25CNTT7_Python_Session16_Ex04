def find_patient_index(records: list, patient_id: str) -> int:
    """Tìm chỉ mục (index) của bệnh nhân trong danh sách dựa trên Mã BN.
    
    Trả về index nếu tìm thấy, ngược lại trả về -1.
    """
    cleaned_id = patient_id.strip().upper()
    for idx, record in enumerate(records):
        # Bẫy 2: Kiểm tra chính xác mã BN bằng cách thêm dấu phân cách "-"
        if record.startswith(cleaned_id + "-"):
            return idx
    return -1

def display_records(records: list) -> None:
    """Duyệt qua danh sách, tách chuỗi và in ra màn hình dưới dạng bảng."""
    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        print("--------------------------------------------------------------------------")
        return

    for idx, record in enumerate(records, start=1):
        # Tách chuỗi theo dấu ký tự phân cách "-"
        parts = record.split("-")
        ma_bn = parts[0]
        ten_bn = parts[1]
        nam_sinh = parts[2]
        chan_doan = parts[3]
        
        print(f"{idx}. [{ma_bn}] {ten_bn:<20} | Năm sinh: {nam_sinh} | Chẩn đoán: {chan_doan}")
    print("--------------------------------------------------------------------------")


def add_patient(records: list) -> None:
    """Tiếp nhận thông tin, chuẩn hóa dữ liệu, loại bỏ dấu '-' và thêm hồ sơ mới."""
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    
    # 1. Nhập và xử lý Mã BN
    raw_id = input("Nhập mã bệnh nhân: ").strip()
    if find_patient_index(records, raw_id) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return
    cleaned_id = raw_id.upper().replace(" ", "")

    # 2. Nhập và xử lý Tên BN (Bẫy loại bỏ dấu trừ)
    raw_name = input("Nhập tên bệnh nhân: ")
    cleaned_name = raw_name.replace("-", " ").strip().title()

    # 3. Nhập và xử lý Năm sinh (Bẫy 1: Kiểm tra tính hợp lệ của năm sinh)
    current_year = 2026
    while True:
        raw_year = input("Nhập năm sinh: ").strip()
        if raw_year.isdigit():
            year = int(raw_year)
            if 1900 <= year <= current_year:
                cleaned_year = str(year)
                break
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")

    # 4. Nhập và xử lý Chẩn đoán (Bẫy loại bỏ dấu trừ)
    raw_diagnosis = input("Nhập chẩn đoán: ")
    cleaned_diagnosis = raw_diagnosis.replace("-", " ").strip().capitalize()

    # Ghép lại thành một chuỗi duy nhất phân cách bởi dấu "-"
    new_record = f"{cleaned_id}-{cleaned_name}-{cleaned_year}-{cleaned_diagnosis}"
    records.append(new_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")


def update_diagnosis(records: list) -> None:
    """Cập nhật chẩn đoán bệnh mới bằng cách rã chuỗi, chỉnh sửa và gán đè chuỗi mới."""
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    raw_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    
    # Tìm vị trí index của bản ghi trong List
    idx = find_patient_index(records, raw_id)
    if idx == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {raw_id.strip().upper()}!")
        return

    # Tách chuỗi cũ để lấy thông tin hiển thị cho bác sĩ
    parts = records[idx].split("-")
    print(f"\nTìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")
    
    # Nhập và chuẩn hóa chẩn đoán mới
    raw_diagnosis = input("Nhập chẩn đoán mới: ")
    cleaned_diagnosis = raw_diagnosis.replace("-", " ").strip().capitalize()
    
    # Cập nhật phần tử cuối cùng (index 3) trong mảng thông tin tạm thời
    parts[3] = cleaned_diagnosis
    
    # Ghép lại thành chuỗi mới và ghi đè trực tiếp vào vị trí index trong records gốc
    records[idx] = "-".join(parts)
    print("\nCập nhật chẩn đoán thành công!")


def generate_age_report(records: list) -> None:
    """Thống kê và báo cáo số lượng bệnh nhân phân loại theo 3 nhóm tuổi."""
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    children = 0
    adults = 0
    elderly = 0
    current_year = 2026

    for record in records:
        parts = record.split("-")
        nam_sinh = int(parts[2])
        age = current_year - nam_sinh
        
        # Phân loại độ tuổi theo yêu cầu nghiệp vụ
        if age < 16:
            children += 1
        elif 16 <= age <= 60:
            adults += 1
        else:
            elderly += 1

    print(f"Trẻ em: {children} bệnh nhân")
    print(f"Trưởng thành: {adults} bệnh nhân")
    print(f"Người cao tuổi: {elderly} bệnh nhân")
    print("--------------------------------------")

def main():
    # Khởi tạo dữ liệu gốc ban đầu dạng List of Strings
    patient_records = [
        "BN001-Nguyen Van A-1985-Viem Phoi",
        "BN002-Tran Thi B-1990-Sot Xuat Huyet",
        "BN003-Le Van C-2015-Viem Phe Quan"
    ]

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_records(patient_records)
        elif choice == "2":
            add_patient(patient_records)
        elif choice == "3":
            update_diagnosis(patient_records)
        elif choice == "4":
            generate_age_report(patient_records)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


if __name__ == "__main__":
    main()