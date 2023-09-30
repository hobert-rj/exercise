def simpleRoots(a, b, c):
    r = []
    delta = (b*b-4*a*c)
    if delta > 0:
        delta **= (0.5)
        r.extend([(-b+delta)/2*a, (-b-delta)/2*a])
    elif delta == 0:
        r.append(-b/2*a)
    return r


a = float(input("Zarib x^2 ra vared konid... "))
b = float(input("Zarib x ra vared konid... "))
c = float(input("Adade sabet ra vared konid... "))

roots = simpleRoots(a, b, c)
if len(roots) == 0:
    print("no simple root!")
else:
    print(f"result: {roots}")
