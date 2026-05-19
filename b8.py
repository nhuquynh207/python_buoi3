import math

arr = []

def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False

    return True


while True:
    print("\n================== MENU ===================")
    print("1. Nhập số phần tử cần nhập và giá trị các phần tử")
    print("2. In ra giá trị các phần tử đang quản lý")
    print("3. In ra giá trị các phần tử chẵn và tính tổng")
    print("4. In ra giá trị lớn nhất và nhỏ nhất trong mảng")
    print("5. In ra các phần tử là số nguyên tố trong mảng và tính tổng")
    print("6. Nhập vào một số và thống kê trong mảng có bao nhiêu phần tử đó")
    print("7. Thêm một phần tử vào vị trí chỉ định")
    print("8. Thoát")
    print("============================================")

    choice = int(input("Lựa chọn của bạn: "))

    if choice == 1:
        n = int(input("Nhập số lượng phần tử: "))

        if n <= 0:
            print("Số lượng phần tử không hợp lệ")
        else:
            arr = []

            for i in range(n):
                x = int(input(f"Nhập phần tử thứ {i + 1}: "))
                arr.append(x)

            print("Nhập mảng thành công")

    elif choice == 2:
        if len(arr) == 0:
            print("Mảng đang rỗng")
        else:
            print("Các phần tử trong mảng:", arr)

    elif choice == 3:
        if len(arr) == 0:
            print("Mảng đang rỗng")
        else:
            tong = 0

            print("Các phần tử chẵn là:", end=" ")

            for x in arr:
                if x % 2 == 0:
                    print(x, end=" ")
                    tong += x

            print("\nTổng các phần tử chẵn là:", tong)


    elif choice == 4:
        if len(arr) == 0:
            print("Mảng đang rỗng")
        else:
            print("Giá trị lớn nhất là:", max(arr))
            print("Giá trị nhỏ nhất là:", min(arr))


    elif choice == 5:
        if len(arr) == 0:
            print("Mảng đang rỗng")
        else:
            tong = 0

            print("Các số nguyên tố là:", end=" ")

            for x in arr:
                if is_prime(x):
                    print(x, end=" ")
                    tong += x

            print("\nTổng các số nguyên tố là:", tong)


    elif choice == 6:
        if len(arr) == 0:
            print("Mảng đang rỗng")
        else:
            k = int(input("Nhập số cần thống kê: "))
            count = arr.count(k)

            print(f"Số {k} xuất hiện {count} lần trong mảng")


    elif choice == 7:
        if len(arr) == 0:
            print("Mảng đang rỗng")
        else:
            value = int(input("Nhập giá trị cần thêm: "))
            pos = int(input("Nhập vị trí cần thêm: "))

            if pos < 0 or pos > len(arr):
                print("Vị trí không hợp lệ")
            else:
                arr.insert(pos, value)
                print("Mảng sau khi thêm:", arr)


    elif choice == 8:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")