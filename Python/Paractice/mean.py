nums = []

try:
    while True:
        nums.append(int(input("Enter a number... ")))
except KeyboardInterrupt:
    s = 0
    for num in nums:
        s += num
    mean = s/len(nums)
    print(f"\n Mean is: {mean}")
