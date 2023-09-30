my_str = input("Enter any... ")

h = ''
for ch in my_str:
    h += 'z' if ch == 's' else ch
my_str = h
print(my_str)