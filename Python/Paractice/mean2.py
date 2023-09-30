import signal, sys

nums = []

def handler(signum, frame):
    s = 0
    for num in nums:
        s += num
    mean = s/len(nums)
    print(f"\n Mean is: {mean}")
    sys.exit(0)

signal.signal(signal.SIGINT, handler)

while True:
    nums.append(int(input("Enter a number... ")))
    
