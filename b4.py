n = int(input("Nhập số lượng phần tử n = "))

arr = []

if n == 0:
    print("Không có ký tự số")

else:

    for i in range(n):
        x = input(f"Nhập ký tự thứ {i + 1}: ")
        arr.append(x)

    found = False

    for x in arr:
        if x.isdigit():
            print(x, end=" ")
            found = True

    if found == False:
        print("Không có ký tự số")