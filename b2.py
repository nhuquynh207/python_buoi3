arr = []
while len(arr) < 10:
    num = int(input(f"Nhập phần tử thứ {len(arr) + 1}: "))

    if num not in arr:
        arr.append(num)
    else:
        print("Phần tử đã tồn tại, nhập lại!")

max_value = arr[0]
position = 0

for i in range(len(arr)):
    if arr[i] > max_value:
        max_value = arr[i]
        position = i

print("Phần tử lớn nhất trong mảng là:", max_value)
print("Vị trí của phần tử đó là:", position)