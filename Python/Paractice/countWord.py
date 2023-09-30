inp = input("Enter any... ").strip()

words = []
h = ''
for i in range(len(inp)):
    if inp[i] in (' ', ','):
        if not inp[i+1] in (' ', ','):
            words.append(h)
            h = ''
        continue
    h += inp[i]
words.append(h)

print(words)
print(len(words))
