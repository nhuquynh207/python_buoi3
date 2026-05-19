n = int(input("Nhập số lượng phần tử n = "))

# Kiểm tra n hợp lệ
if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")

elif n == 0:
    print("Không phải dãy số fibonacci")

else:
    arr = []

    for i in range(n):
        x = int(input(f"Nhập phần tử thứ {i + 1}: "))
        arr.append(x)

    is_fibo = True

    if n >= 3:
        for i in range(2, n):
            if arr[i] != arr[i - 1] + arr[i - 2]:
                is_fibo = False
                break

    if n >= 2:
        if arr[0] != 0 or arr[1] != 1:
            is_fibo = False

    if is_fibo:
        print("Là dãy số fibonacci")
    else:
        print("Không phải dãy số fibonacci")