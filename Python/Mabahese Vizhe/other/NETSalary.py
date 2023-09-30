label = ["Hoghooghe paye", "Haghe maskan",
         "Haghe olad", "Eidy", "Padash", "Ezafe kar", ]
numbers = []

for i in range(len(label)):
    a = int(input(label[i] + " ra vared namaiid: "))
    numbers.append(a)

salary = 0
for num in numbers:
    salary += num

if salary >= 4000000:
    NETSalary = salary - 0.1*salary + 120000
elif 4000000 > salary >= 3000000:
    NETSalary = salary - 0.07*salary + 50000
elif 3000000 > salary >= 2000000:
    NETSalary = salary - 0.05*salary
else:
    NETSalary = salary
print("Hoghooghe shoma bad az maliat barbar ba", NETSalary, "mibashad.")
