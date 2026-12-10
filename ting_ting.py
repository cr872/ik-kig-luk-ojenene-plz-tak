from time import perf_counter
import matplotlib.pyplot as plt

#den her funktion er ansvarlig for at lave linæerinterpolation
def lerp(p0: tuple[float, float], p1: tuple[float, float], t: float)->tuple[float, float]:
    x0, y0 = p0
    x1, y1 = p1

    x=x0 +(x1 -x0)*t
    y=y0 +(y1-y0)*t

    return (x,y)

#den her funktion er ansvarlig for at beregne alle punkterne i bezierkurven
def bezier_casteljau(p0: tuple[float, float], p1: tuple[float, float],
                     p2: tuple[float, float], p3: tuple[float, float],
                     p4: tuple[float, float], p5: tuple[float, float],
                     p6: tuple[float, float], p7: tuple[float, float], t: float)->tuple[float, float]:

    q1=lerp(p0,p1,t)
    q2=lerp(p1,p2,t)
    q3=lerp(p2,p3,t)
    q4=lerp(p3,p4,t)
    q5=lerp(p4,p5,t)
    q6=lerp(p5,p6,t)
    q7=lerp(p6,p7,t)


    r1=lerp(q1,q2,t)
    r2=lerp(q2,q3,t)
    r3=lerp(q3,q4,t)
    r4=lerp(q4,q5,t)
    r5=lerp(q5,q6,t)
    r6=lerp(q6,q7,t)

    s1=lerp(r1,r2,t)
    s2=lerp(r2,r3,t)
    s3=lerp(r3,r4,t)
    s4=lerp(r4,r5,t)
    s5=lerp(r5,r6,t)

    t1=lerp(s1,s2,t)
    t2=lerp(s2,s3,t)
    t3=lerp(s3,s4,t)
    t4=lerp(s4,s5,t)

    u1=lerp(t1,t2,t)
    u2=lerp(t2,t3,t)
    u3=lerp(t3,t4,t)

    v1=lerp(u1,u2,t)
    v2=lerp(u2,u3,t)

    w1=lerp(v1,v2,t)

    #til hvilket punkt kurven skal nå kommer an på hvad jeg sætter efter return
    return w1


#den her variable beslutter hvor mange gange kurven bliver beregnet
rt=1000

if __name__ == "__main__":
    for i in range(rt):

        kontrol_punkter = [(1,3),(4,1),(5,6),(3,5),(6,5),(5,3),(8,4),(9,7)]

        #den her variable beslutter hvor mange hvor præsist kurven bliver beregnet
        antal_skridt = 1000
        kurve_x = []
        kurve_y = []

        #tidstagning starter
        start = perf_counter()
        for i in range(antal_skridt+1):
            t=i / antal_skridt
            px,py=bezier_casteljau(kontrol_punkter[0],kontrol_punkter[1],kontrol_punkter[2],kontrol_punkter[3],
                                   kontrol_punkter[4],kontrol_punkter[5],kontrol_punkter[6],kontrol_punkter[7], t)
            kurve_x.append(px)
            kurve_y.append(py)
        #tidstagning sluter
        end = perf_counter()

        #hvor langtid det tog at beregne kurven bliver printet ud i terminalen så vi kan bruge det
        print(end-start)
        rt+1


#her bliver kurven tegnet på skærmen
fig, ax = plt.subplots()

ax.plot(kurve_x,kurve_y,'r-',linewidth=2, label='bezierkurve')

ax.plot([p[0] for p in kontrol_punkter], [p[1] for p in kontrol_punkter], 'bo--', linewidth=0.5, label='Kontrolpunkter')

ax.set_title('bezierkurve')
ax.legend()
ax.grid(True)
ax.axis('equal')
plt.show()