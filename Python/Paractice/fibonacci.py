from validInput import inputNum


def fibonacci(n: int):
    """Takes a number as a term of fibonacci sequence and then returns that term's value."""
    a: int = 0
    b: int = 1
    if n == 1:
        return b
    for _ in range(1, n):
        h = a + b
        a = b
        b = h
    return b


r = fibonacci(inputNum("Which term of Fibonacci sequence do you want? ", downLim=1))
print(f"result: {r}")
