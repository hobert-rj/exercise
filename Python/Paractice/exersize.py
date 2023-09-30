l = [1, 'dd', True, [2, False], 'hello']

print("index | type | value")

for index, el in enumerate(l):
    print(f"{index} | {type(el).__name__} | {el}")

