salary = {
    "sum": 0,
    "netSalary": 0,
    "details": {
        "Hoghooghe paye": 0,
        "Haghe maskan": 0,
        "Haghe olad": 0,
        "Eidy": 0,
        "Padash": 0,
        "Ezafe kar": 0,
    }
}

print("Etelate hoghooghi ra be toman vared konid...")
for key in salary["details"]:
    salary["details"][key] = int(input(f"{key} ra vared konid... "))
    
for num in salary["details"].values():
    salary["sum"] += num
print(f'hoghoghe shoma ghabl az maliat: {salary["sum"]}')

salary["netSalary"] = round(salary["sum"]*0.9 + 280000 if salary["sum"] >= 4000000 else salary["sum"]*0.93 + 160000 if 4000000 >
                            salary["sum"] >= 3000000 else salary["sum"]*0.95 + 100000 if 3000000 > salary["sum"] >= 2000000 else salary["sum"], 2)
print(f'hoghoghe shoma bad az maliat: {salary["netSalary"]}')
