transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# 1. Tách chuỗi theo dấu '|'
# Kết quả trả về một danh sách (list) gồm 4 phần tử
data = transaction.split('|')

# 2. Gán vào biến và chuẩn hóa từng phần tử
# Phải .strip() lại từng phần tử vì khi split vẫn còn dính khoảng trắng
student_name = data[0].strip().title()    # Chuẩn hóa tên: xóa khoảng trắng, viết hoa đầu từ
course_code = data[1].strip()             # Chuẩn hóa mã khóa học: chỉ xóa khoảng trắng
amount = int(data[2].strip())             # Ép kiểu sang số nguyên để tính toán và định dạng
status = data[3].strip().upper()          # Chuẩn hóa trạng thái: xóa khoảng trắng, in hoa toàn bộ


print("--- BÁO CÁO GIAO DỊCH ---")
print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"Số tiền: {amount:,} VND")      
print(f"Trạng thái: {status}")
