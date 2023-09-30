scores = []
for i in range(1, 21):
    score = int(input("Enter Score {}: ".format(i)))
    scores.append(score)

sortedScores = []
for i in range(20):
    if (i == 0) or (scores[i] > sortedScores[- 1]):
        sortedScores.append(scores[i])
    else:
        pos = 0
        while pos < len(sortedScores):
            if scores[i] <= sortedScores[pos]:
                sortedScores.insert(pos, scores[i])
                break
            pos += 1

print(sortedScores)