num = int(input("enter a number:"))
if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(num, "aval nist!!!")
            break
    else:
        print(num, "aval ast!")


num = 12345
print(str(num)[::-1])
