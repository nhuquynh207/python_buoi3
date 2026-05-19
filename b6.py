n = int(input("Nhập số lượng phần tử n = "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")

elif n == 0:
    print("Mảng không có phần tử nào")

else:
    arr = []

    for i in range(n):
        x = int(input(f"Nhập phần tử thứ {i + 1}: "))
        arr.append(x)

    max1 = max(arr)
    max2 = None

    for x in arr:
        if x != max1:
            if max2 is None or x > max2:
                max2 = x

    if max2 is not None:
        print("Số lớn thứ hai trong mảng là:", max2)
    else:
        print("Không tồn tại số lớn thứ hai")