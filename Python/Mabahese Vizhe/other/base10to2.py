x = int(input("Enter a number... "))
v = 1
while v <= x//2:
    v *= 2
r = 0
while v:
    if x < v:
        r = r*10 + 0
    else:
        r = r*10 + 1
        x -= v
    v //= 2
print(r)
