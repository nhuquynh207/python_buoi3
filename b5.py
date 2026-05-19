n = int(input("Nhập số lượng phần tử n = "))

if n < 0:
    print("Số lượng phần tử không được âm")

elif n == 0:
    print("Mảng không có phần tử")

else:
    arr = []
    for i in range(n):
        x = input(f"Nhập phần tử thứ {i + 1}: ")
        arr.append(x)

    tong = 0
    found = False

    for x in arr:
        if x.lstrip("-").isdigit():
            tong += int(x)
            found = True

    if found:
        print("Tổng các ký tự số là:", tong)
    else:
        print("Không có phần tử nào là số")