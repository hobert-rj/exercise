from cmath import pi


def ci_border(r):
    return r*2*pi


def ci_area(r):
    return r*r*pi


r = float(input("Shoae dayere ra vared konid... "))
print(f"Mohit barabar: {round(ci_border(r),2)}")
print(f"Mashat barabar: {round(ci_area(r),2)}")
