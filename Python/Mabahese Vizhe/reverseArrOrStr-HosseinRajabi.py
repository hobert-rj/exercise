inp = input("Enter any... ")

# روش اول
str1 = ''
for ch in inp:
    str1 = ch + str1
print(str1)

# روش دوم
str2 = inp[::-1]
print(str2)

# روش اول
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
arr = arr[::-1]
print(arr)

# روش دوم
arr2 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
arr2len = len(arr2)
for i in range(arr2len//2):
    l = arr2len-i-1
    arr2[i], arr2[l] = arr2[l], arr2[i]
print(arr2)
