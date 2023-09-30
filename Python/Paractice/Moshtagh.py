x = []


def derivative(values):
    result = []
    for pair in values:
        a = pair[0]*pair[1]
        b = pair[1]-1
        result.append([a, b])
    return result


def print_equation(values, msg=''):
    str = ""
    for pair in values:
        show_a = ''
        if pair[0] == 0:
            continue
        elif pair[0] == -1:
            show_a = '-'
        elif pair[0] != 1:
            show_a = pair[0]
        str += f" {show_a}{'' if pair[1] == 0 else 'X' if pair[1] == 1 else f'X^{pair[1]}'} +"
    print(msg, str[:-1])


print("Be in format vared koind: aX^b (a: zarib X va b tavane X), Type 'calc' to end.")
while True:
    a = input("Enter a: ")
    if a == 'calc':
        break
    b = input("Enter b: ")
    x.append([int(a), int(b)])
    print("badi ra vared konid")


print_equation(x, "Voroodi: ")
print_equation(derivative(x), "Moshtagh aval: ")
print_equation(derivative(derivative(x)), "Moshtagh dovom: ")
