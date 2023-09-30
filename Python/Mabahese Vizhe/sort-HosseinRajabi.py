scores = [int(input(f"Enter {i}'th score: ")) for i in range(1,21)]
print(scores)
for i in range (1, len(scores)):
	while scores[i] < scores[i-1] and i>0:
		scores[i-1], scores[i] = scores[i], scores[i-1]
		i -= 1
print(scores)