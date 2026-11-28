# Capa de prueba PLA: 3 contornos del área de la caja + 4 cuadros llenos en las esquinas
import math
Z=0.3; W=1.0; FIL=1.75
EPM=W*Z/(math.pi*(FIL/2)**2)
F=900  # 15 mm/s
x0,x1,y0,y1=-58,58,-68,83
o=[]; pos=[0,0]
def mv(x,y,f=6000): o.append(f"G1 X{x:.2f} Y{y:.2f} F{f}"); pos[:]=[x,y]
def ex(x,y):
    d=math.hypot(x-pos[0],y-pos[1]); o.append(f"G1 X{x:.2f} Y{y:.2f} E{d*EPM:.4f} F{F}"); pos[:]=[x,y]
def travel(x,y):
    o.append("G1 E-2 F2400"); o.append("G1 Z1.0 F1200"); mv(x,y); o.append(f"G1 Z{Z} F600"); o.append("G1 E2 F1200")
o+=["; capa de prueba caja PLA 0.8","M140 S60","M104 S210","M106 P2 S1.0 H-1","M106 P0 S0",
    "M190 S60","M109 S210","G29 S1","G90","M83","G92 E0","G1 Z5 F1200"]
# purga en el borde frontal
mv(-40,-80); o.append(f"G1 Z{Z} F600"); pos[:]=[-40,-80]; ex(40,-80); ex(40,-79)
for i in range(3):
    a=i*0.9; travel(x0+a,y0+a)
    for (x,y) in [(x1-a,y0+a),(x1-a,y1-a),(x0+a,y1-a),(x0+a,y0+a)]: ex(x,y)
S=25
for (cx,cy) in [(x0+3,y1-3-S),(x1-3-S,y1-3-S),(x1-3-S,y0+3),(x0+3,y0+3)]:
    travel(cx,cy); y=cy; k=0
    while y<=cy+S:
        ex(cx+S if k%2==0 else cx, y); y+=1.0; k+=1
        if y<=cy+S: ex(pos[0], y)
o+=["G1 E-2 F2400","G1 Z20 F1200","M104 S0","M140 S60","M106 P0 S0","; fin"]
open("capa_prueba_caja2.gcode","w").write("\n".join(o)+"\n")
print(len(o),"líneas")
