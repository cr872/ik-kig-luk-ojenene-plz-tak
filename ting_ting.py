from time import perf_counter
import matplotlib.pyplot as plt

def lerp(p0: tuple[float, float], p1: tuple[float, float], t: float)->tuple[float, float]:
    x0, y0 = p0
    x1, y1 = p1

    x=x0 +(x1 -x0)*t
    y=y0 +(y1-y0)*t

    return (x,y)

def bezier_casteljau(p0: tuple[float, float], p1: tuple[float, float],
                     p2: tuple[float, float], t: float)->tuple[float, float]:

    q1=lerp(p0,p1,t)
    q2=lerp(p1,p2,t)

    r1=lerp(q1,q2,t)
    return r1


if __name__ == "__main__":

    kontrol_punkter = [(1,3),(4,1),(5,6)]

    antal_skridt = 10000000
    kurve_x = []
    kurve_y = []
    start = perf_counter()
    for i in range(antal_skridt+1):
        t=i / antal_skridt
        px,py=bezier_casteljau(kontrol_punkter[0],kontrol_punkter[1],kontrol_punkter[2], t)
        kurve_x.append(px)
        kurve_y.append(py)
    end = perf_counter()
    print(end-start)

fig, ax = plt.subplots()

ax.plot(kurve_x,kurve_y,'r-',linewidth=2, label='bezierkurve')

ax.plot([p[0] for p in kontrol_punkter], [p[1] for p in kontrol_punkter], 'bo--', linewidth=0.5, label='Kontrolpunkter')

ax.set_title('bezierkurve')
ax.legend()
ax.grid(True)
ax.axis('equal')
plt.show()