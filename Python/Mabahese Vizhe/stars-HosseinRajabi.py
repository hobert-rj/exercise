for i in range(1,6):
	print(' '*(5-i), '*'*i, sep='')
	
for i in range(1,10,2):
	e = (9-i)//2
	print(' '*e, '*'*i, sep='')
	
i = 1
c = 2
while i > 0:
	e = (9-i)//2
	print(' '*e, '*'*i, sep='')
	if i==9:
		c = -2
	i += c