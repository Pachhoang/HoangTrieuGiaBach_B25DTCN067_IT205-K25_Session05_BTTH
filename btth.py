n = int(input("Nhập số lượng nhân viên: "))

for i in range(n):
    print()

    name = input("Nhập tên nhân viên: ")
    work_days = int(input("Nhập số ngày làm: "))
    if work_days < 0 or work_days > 22:
        print("Dữ liệu không hợp lệ")
        continue  
    if work_days == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue

    print(f"{name}: ", end="")
    for j in range(work_days):  
        for k in range(1):     
            print("*", end="")
    print()

    if work_days >= 18:
        print("Làm việc chăm chỉ")
    elif work_days < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")