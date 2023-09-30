from cmath import pi


def ci_border(r):
    p = r*2*pi
    print(f"Mohit barabar: {round(p,2)}")


def ci_area(r):
    s = r*r*pi
    print(f"Mashat barabar: {round(s,2)}")


r = float(input("Shoae dayere ra vared konid... "))
ci_border(r)
ci_area(r)
