x = int(input("Enter a number... "))
r = ""
while x:
    m = x & 1
    r = str(m) + r
    x >>= 1
print(r)
