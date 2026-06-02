# --- Cấu trúc dữ liệu khởi tạo mẫu (Mock Data) ---
students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0,
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5,
    },
]


def validate_score(score_input):
    """
    Kiểm tra chuỗi nhập vào có phải số thực hợp lệ từ 0 đến 10 hay không.
    Không sử dụng try-except, xử lý hoàn toàn bằng thao tác chuỗi.
    """
    # Xóa khoảng trắng thừa
    score_input = score_input.strip()

    if not score_input:
        return False

    # Đếm số dấu chấm trong chuỗi
    dot_count = score_input.count(".")

    # Số thực hợp lệ chỉ chứa tối đa 1 dấu chấm
    if dot_count > 1:
        return False

    if dot_count == 1:
        # Tách chuỗi thành phần nguyên và phần thập phân bằng dấu chấm
        parts = score_input.split(".")
        # Cả 2 phần phải hoàn toàn là các ký số
        if not (parts[0].isdigit() and parts[1].isdigit()):
            return False
    else:
        # Nếu không có dấu chấm, chuỗi bắt buộc phải là số nguyên
        if not score_input.isdigit():
            return False

    # Ép kiểu sang số thực để kiểm tra khoảng giá trị từ 0 đến 10
    score_value = float(score_input)
    if 0 <= score_value <= 10:
        return True

    return False


def find_student_by_id(student_list, student_id):
    """
    Tìm kiếm học viên trong danh sách dựa vào ID.
    Trả về dictionary của học viên nếu tìm thấy, ngược lại trả về None.
    """
    for student in student_list:
        if student["student_id"] == student_id:
            return student
    return None


def get_rank(average_score):
    """
    Nhận vào điểm trung bình và trả về chuỗi xếp loại tương ứng.
    """
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


def display_students(student_list):
    """Chức năng 1: Hiển thị danh sách toàn bộ học viên."""
    print("\n--- DANH SÁCH HỌC VIÊN ---")
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return

    stt = 1
    for student in student_list:
        print(
            f"{stt}. Mã: {student['student_id']} | Tên: {student['name']:<15} | Toán: {student['math_score']:<4} | Anh: {student['english_score']}"
        )
        stt += 1


def add_student(student_list):
    """Chức năng 2: Thêm học viên mới kèm chuẩn hóa và bắt lỗi dữ liệu."""
    print("\n--- THÊM HỌC VIÊN MỚI ---")

    # Bẫy 1: Kiểm tra trùng mã học viên
    while True:
        student_id = input("Nhập mã học viên mới: ").strip().upper()
        if not student_id:
            print("Mã học viên không được để trống!")
            continue

        existing_student = find_student_by_id(student_list, student_id)
        if existing_student is not None:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break

    # Bẫy 4: Kiểm tra tên học viên rỗng
    while True:
        name = input("Nhập tên học viên: ").strip()
        if name == "":
            print("Tên học viên không được để trống hoặc chỉ chứa khoảng trắng!")
        else:
            # Chuẩn hóa Title Case (Viết hoa chữ cái đầu mỗi từ)
            name = name.title()
            break

    # Bẫy 2: Nhập điểm Toán (Sử dụng hàm validate_score)
    while True:
        math_input = input("Nhập điểm Toán: ")
        if validate_score(math_input):
            math_score = float(math_input)
            break
        else:
            print("Điểm không hợp lệ, phải là số từ 0 đến 10!")

    # Bẫy 2: Nhập điểm Anh (Sử dụng hàm validate_score)
    while True:
        english_input = input("Nhập điểm Anh: ")
        if validate_score(english_input):
            english_score = float(english_input)
            break
        else:
            print("Điểm không hợp lệ, phải là số từ 0 đến 10!")

    # Tạo object học viên mới để lưu vào list
    new_student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score,
    }
    student_list.append(new_student)
    print("Thêm học viên thành công!")


def update_score(student_list):
    """Chức năng 3: Cập nhật điểm thi theo mã học viên."""
    print("\n--- CẬP NHẬT ĐIỂM THI ---")
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()

    student = find_student_by_id(student_list, student_id)

    if student is None:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    print(f"Tìm thấy học viên: {student['name']}")

    # Cập nhật điểm Toán mới kèm kiểm tra tính hợp lệ
    while True:
        math_input = input("Nhập điểm Toán mới: ")
        if validate_score(math_input):
            student["math_score"] = float(math_input)
            break
        else:
            print("Điểm không hợp lệ, phải là số từ 0 đến 10!")

    # Cập nhật điểm Anh mới kèm kiểm tra tính hợp lệ
    while True:
        english_input = input("Nhập điểm Anh mới: ")
        if validate_score(english_input):
            student["english_score"] = float(english_input)
            break
        else:
            print("Điểm không hợp lệ, phải là số từ 0 đến 10!")

    print(f"Thành công: Đã cập nhật điểm cho học viên {student_id}!")


def evaluate_students(student_list):
    """Chức năng 4: Đánh giá học lực toàn bộ học viên."""
    print("\n--- ĐÁNH GIÁ HỌC LỰC ---")
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return

    for student in student_list:
        # Tính điểm trung bình
        avg_score = (student["math_score"] + student["english_score"]) / 2
        # Gọi helper function để lấy xếp loại
        rank = get_rank(avg_score)
        print(
            f"Mã: {student['student_id']} | Tên: {student['name']:<15} | ĐTB: {avg_score:<5.2f} | Xếp loại: {rank}"
        )


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")
    print("====================================================")

    choice = input("Chọn chức năng (1-5): ").strip()

    if choice == "1":
        display_students(students)
    elif choice == "2":
        add_student(students)
    elif choice == "3":
        update_score(students)
    elif choice == "4":
        evaluate_students(students)
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        # Bẫy 3: Người dùng nhập sai lựa chọn menu ngoài phạm vi từ 1 đến 5
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
