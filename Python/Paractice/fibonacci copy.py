import timeit

def f(n):
    """Returns Factoreal of n"""
    r = 1
    for i in range(2, n+1):
        r *= i
    return r

def f2(n):
    """Returns Factoreal of n"""
    if n == 1:
        return 1
    return n * f2(n-1)

n = int(input("Enter Number... "))

# زمان بدون تابع بازگشتی
start_time = timeit.default_timer()
print(f"result: {f(n)}")
print('Duration for non-recursive:',timeit.default_timer() - start_time)

# زمان با تابع بازگشتی
start_time = timeit.default_timer()
print(f"result: {f2(n)}")
print('Duration for recursive:',timeit.default_timer() - start_time)
