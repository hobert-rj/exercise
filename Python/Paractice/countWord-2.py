inp = input("Enter any... ").strip()

words = []
h = ''
for ch in inp:
    if ch in (' ', ','):
        if h:
            words.append(h)
            h = ''
        continue
    h += ch
words.append(h)

print(words)
print(len(words))
