my_str = input("Enter any... ").strip()

word_count = 0
for i in range(len(my_str)):
    if my_str[i] in (' ',','):
        if not my_str[i+1] in (' ',','):
            word_count += 1
else:
    word_count += 1

print(word_count)
