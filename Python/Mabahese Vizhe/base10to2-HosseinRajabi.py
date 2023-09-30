x = int(input("Enter a number... "))
r = ""
while x:
    m = x % 2
    r = str(m) + r
    x //= 2
print(r)
