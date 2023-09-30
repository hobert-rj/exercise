from math import cos, tan, sin, radians
from functools import partial

round3 = partial(round, ndigits=3)

# روش اول
for d in range(0, 91, 2):
    r = radians(d)
    print(f"{d} degree:\nsin: {round3(sin(r))}, cos: {round3(cos(r))}, tan: {round3(tan(r))}")


radF2 = radians(2)  # راديان زاويه 2 درجه
radF91 = radians(91)  # راديان زاويه 91 درجه
# روش دوم
r1 = 0
while r1 < radF91:
    print(
        f"sin: {round3(sin(r1))}, cos: {round3(cos(r1))}, tan: {round3(tan(r1))}")
    r1 += radF2
    
from numpy import arange
# روش سوم
for r in arange(0, radF91, radF2):
    print(f"sin: {round3(sin(r))}, cos: {round3(cos(r))}, tan: {round3(tan(r))}")
