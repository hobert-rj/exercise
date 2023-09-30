scores = [int(input(f"Enter {i}'th score: ")) for i in range(1,21)]
print(scores)
for i in range (len(scores)):
	for j in range(i+1, len(scores)):
		if scores[i] > scores[j]:
			scores[i], scores[j] = scores[j], scores[i]
print(scores)