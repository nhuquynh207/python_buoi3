arr = []

for i in range(10):
    num = int(input(f"Nhập phần tử thứ {i + 1}: "))
    arr.append(num)

count = 0

for x in arr:
    if x >= 10:
        count += 1

print("Số lượng số nguyên lớn hơn hoặc bằng 10 là:", count)