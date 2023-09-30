scores = []
for i in range(1, 21):
    score = int(input("Enter Score {}: ".format(i)))
    scores.append(score)

count = dict()
for score in scores:
    if score in count:
        count[score] += 1
    else:
        count[score] = 1

for i in count:
    print(i, count[i], sep=" : ")
