scores = [int(input(f"Enter {i}'th score: ")) for i in range(1, 21)]
counter = {}
for score in scores:
    if score in counter:
        counter[score] += 1
    else:
        counter[score] = 1
        
print("--------result--------")
for key in counter:
    print(f"nomre {key}, {counter[key]} bar tekrar shode.")
