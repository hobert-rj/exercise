Id = Id2 = input("Code meli ra vared konid... ")

# روش اول
if '-' in Id:
    Id = Id.replace('-', '')
    print("Code meli daraye khate tire bood va tashih shod!")
print(Id)

# روش دوم
h = ''
err = False
for ch in Id2:
    if ch == '-':
        err = True
    else:
        h += ch
else:
    if err:
        print("Code meli daraye khate tire bood va tashih shod!")
Id2 = h
print(Id2)

# چک کردن کد ملی بودن در حد متوسط
if not Id.isdigit() or len(Id) != 10:
    print("Code vared shode motabar nist!")
