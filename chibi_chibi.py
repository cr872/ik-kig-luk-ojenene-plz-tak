
x=float(6)
y=float(7)

u=(x,y)

print(u)

type p = tuple[float, float]

def lerp(p0: p, p1: p, t: float) -> p:
    x0, y0 = p0
    x1, y1 = p1

    x=x0 +(x1 -x0)*t
    y=y0 +(y1-y0)*t

    return (x,y)

def rekursion(l: list[p], t):
    len_l2 = len(l) - 1
    l2 = []

    if len_l2 == 0:
        return l[0]

    for i in range(len_l2):
        l2.append(lerp(l[i], l[i + 1], t))

    return rekursion(l2, t)

rekursion([(10, 10), (20, 20), (40, -10)], 0.5)
