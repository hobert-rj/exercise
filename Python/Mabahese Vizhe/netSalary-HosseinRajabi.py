msg = "Etelate hoghooghi ra be soorat zir vared konid\nhoghooghe paye, haghe maskan, haghe olad, eidy, padash, ezafe kar\nbad az har adad ',' begozarid\nbe toman vared konid... "
nums = [int(x) for x in input(msg).split(',')]
salary = sum(nums)
salary = round(salary*0.9 + 280000 if salary >= 4000000 else salary*0.93 + 160000 if 4000000 >
             salary >= 3000000 else salary*0.95 + 100000 if 3000000 > salary >= 2000000 else salary, 2)
print(f"hoghoghe shoma bad az maliat: {salary}")
