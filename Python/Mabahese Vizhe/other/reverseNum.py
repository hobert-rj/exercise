num = int(input("Enter a number... "))
result = 0
while num:
    last = num % 10
    result = result * 10 + last
    num //= 10
print(result)
