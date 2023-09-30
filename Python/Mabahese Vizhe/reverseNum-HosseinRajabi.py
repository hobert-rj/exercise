x = int(input("Enter a number... "))
r = 0
while x:
    d = x % 10
    r = r * 10 + d
    x //= 10
print(r)
