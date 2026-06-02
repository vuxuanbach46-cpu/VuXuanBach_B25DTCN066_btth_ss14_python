grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


# case 1 :
def display_grades(book) :
  if not grade_book :
    print("Danh sách hiện tại đang trống")
    return 
  
  print('--- BẢNG ĐIỂM HỌC SINH ---')
  print("Mã SV | Tên Học Sinh        | Điểm Toán | Điểm Anh | ĐTB")
  print("-----------------------------------------------------------------------")
  for value in grade_book :
    print(f"{value['id']:<6}| {value['name']:<20}| {value['info'][0]:<10}| {value['info'][1]:<10}| {(value['info'][0] + value['info'][1]) / 2 :.2f}")
  
  print("-----------------------------------------------------------------------")

# case 2 :
def add_student(book) :
  while True :
    id_new = input('Nhập mã sinh viên: ').strip().upper()
    found = False
    for index , value in enumerate(book) :
      if id_new == value['id'] :
        found = True
        print(f"Lỗi: Mã học sinh {id_new} đã tồn tại! Vui lòng nhập mã khác.")
        break
      
    if found :
      continue
    break
        
  if not found :
    name_new = input("Nhập tên sinh viên: ").strip().title()
    math_new = float(input("Nhập điểm toán: "))
    english_new = float(input("Nhập điểm Anh: "))
    
    student_new = {"id": id_new, "name": name_new, "info": (math_new, english_new)}
    
    grade_book.append(student_new)
    
    print(f"Thành công: Đã thêm học sinh {id_new} vào hệ thống!")
    
# case 3:
def update_scores(book) :
  id_update = input('Nhập mã sinh viên cần cập nhật: ').strip().upper()
  found = False
  for index , value in enumerate(book) :
    if id_update == value['id'] :
      found = True
      
      while True :
        math_new = float(input("Nhập điểm toán: "))
        if math_new < 0 or math_new > 10 :
          print("Vui lòng nhập điểm trong khoảng 0 đến 10")
          continue
        break
      while True :
        english_new = float(input("Nhập điểm Anh: "))
        if english_new < 0 or english_new > 10 :
          print("Vui lòng nhập điểm trong khoảng 0 đến 10")
          continue
        break
      
      value['info'] = (math_new , english_new)
        
      print(f"Đã cập nhật điểm thành công cho sinh viên {value['id']}")
      break
        
  if not found :
    print("Không tìm thấy mã sinh viên !!")
    

# case 4 :  
def delete_student(book) :
  id_update = input('Nhập mã sinh viên cần xóa: ').strip().upper()
  found = False
  for index , value in enumerate(book) :
    if id_update == value['id'] :
      found = True
      book.pop(index) 
      print(f"Đã xóa thành công cho sinh viên {value['id']}")
      break
        
  if not found :
    print("Không tìm thấy mã sinh viên !!")
    

  
while True :
  choice = input("""\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5):_""")
  
  if choice.strip() == '' :
    print("   Không được để trống")
    continue
  try:
    choice = int(choice)
  except ValueError :
    print("    Vui lòng nhập số nguyên")
    continue
  
  match choice :
    case 1 :
        display_grades(grade_book)
    case 2 :
        add_student(grade_book)
    case 3 :
        update_scores(grade_book)
    case 4 :
        delete_student(grade_book)
    case 5 :
        print("Cảm ơn bạn đã sử dụng hệ thống !")
        break
    case _ :
        print ("Vui lòng nhập lựa chọn từ 1 đến 5")
        continue