grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def find_student_by_id(book, student_id):
    """Tìm kiếm học sinh trong sổ điểm theo mã số định danh.

    Args:
        book (list): Danh sách chứa các dictionary hồ sơ học sinh.
        student_id (str): Mã học sinh cần tìm kiếm.

    Returns:
        dict: Hồ sơ học sinh nếu tìm thấy, ngược lại trả về None.
    """
    clean_id = student_id.strip().upper()
    for student in book:
        if student["id"] == clean_id:
            return student
    return None

def input_score(prompt_message):
    """Bắt lỗi nhập liệu và kiểm tra phạm vi hợp lệ của điểm số.

    Args:
        prompt_message (str): Câu lệnh hướng dẫn nhập liệu hiển thị trên terminal.

    Returns:
        float: Giá trị điểm số hợp lệ nằm trong đoạn [0.0, 10.0].
    """
    while True:
        try:
            score = float(input(prompt_message))
            if 0.0 <= score <= 10.0:
                return score
            print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10!")
        except ValueError:
            print("Lỗi: Định dạng không hợp lệ! Vui lòng nhập vào một số thực.")

def show_menu():
    """Hiển thị giao diện menu điều hướng của hệ thống quản lý điểm số."""
    print("""
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================""")

def display_grades(book):
    """In toàn bộ danh sách học sinh kèm điểm số và điểm trung bình ra terminal."""
    if not book:
        print("\nHệ thống chưa có dữ liệu học sinh.")
        return

    print("\n--- BẢNG ĐIỂM HỌC SỐ ---")
    print(f"{'Mã SV':<6} | {'Tên Học Sinh':<18} | {'Điểm Toán':<9} | {'Điểm Anh':<8} | {'ĐTB':<5}")
    print("-" * 63)
    
    for student in book:
        math, english = student["info"]
        dtb = (math + english) / 2
        print(f"{student['id']:<6} | {student['name']:<18} | {math:<9.1f} | {english:<8.1f} | {dtb:<5.2f}")
    print("-" * 63)

def add_student(book):
    """Thêm một hồ sơ học sinh mới vào danh sách sau khi đã kiểm tra trùng lặp mã."""
    while True:
        input_id = input("Nhập mã học sinh mới: ").strip().upper()
        if find_student_by_id(book, input_id) is not None:
            print(f"Lỗi: Mã học sinh {input_id} đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break

    input_name = input("Nhập tên học sinh: ").strip()
    math_score = input_score("Nhập điểm Toán: ")
    english_score = input_score("Nhập điểm Anh: ")

    new_student = {
        "id": input_id,
        "name": input_name,
        "info": (math_score, english_score)
    }
    
    book.append(new_student)
    print(f"Thành công: Đã thêm học sinh {input_id} vào hệ thống!")

def update_scores(book):
    """Cập nhật lại điểm số của học sinh bằng cách tạo và ghi đè một tuple hoàn toàn mới."""
    input_id = input("Nhập mã học sinh cần cập nhật: ")
    student = find_student_by_id(book, input_id)

    if student is None:
        print(f"Lỗi: Không tìm thấy học sinh mang mã {input_id.strip().upper()}!")
        return

    new_math = input_score("Nhập điểm Toán mới: ")
    new_english = input_score("Nhập điểm Anh mới: ")

    student["info"] = (new_math, new_english)
    print(f"Thành công: Đã cập nhật điểm cho học sinh {student['id']}!")

def delete_student(book):
    """Xóa bỏ hoàn toàn một dictionary hồ sơ học sinh ra khỏi list lớp học."""
    input_id = input("Nhập mã học sinh cần xóa: ")
    student = find_student_by_id(book, input_id)

    if student is None:
        print(f"Lỗi: Không tìm thấy học sinh mang mã {input_id.strip().upper()}!")
        return

    book.remove(student)
    print(f"Thành công: Đã xóa hồ sơ học sinh {student['id']} khỏi hệ thống!")

def main():
    """Vận hành luồng xử lý chính của chương trình quản lý điểm số."""
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                display_grades(grade_book)
            case "2":
                add_student(grade_book)
            case "3":
                update_scores(grade_book)
            case "4":
                delete_student(grade_book)
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn số từ 1 đến 5.")

if __name__ == "__main__":
    main()