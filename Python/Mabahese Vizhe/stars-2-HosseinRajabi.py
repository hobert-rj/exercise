for i in range(1,6):
	for j in range(5-i):
		print(' ', end='')
	for j in range(i):
		print('*', end='')
	print()
	
for i in range(1,10,2):
	for j in range((9-i)//2):
		print(' ', end='')
	for j in range(i):
		print('*', end='')
	print()
	
i = 1
c = 2
while i > 0:
	for j in range((9-i)//2):
		print(' ', end='')
	for j in range(i):
		print('*', end='')
	print()
	if i==9:
		c = -2
	i += c
