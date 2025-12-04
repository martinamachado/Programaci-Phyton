# P001_RO022_Area Triangle_v02.py

from math import *

print("Càlcul de l'àrea d'un trinagle. Costats en cm, àrea en cm2")
print ()

a = int(input("costat a = ")) # int -- topus de dades int(enter,
b = int(input("costat b = "))
c = int(input("costat a = ")) 

t = (a + b + c) / 2 # t -- la meitat del perímetre
area = round(sqrt(t*(t-a)+(t-b)+(t-c)),3)

print("Semiperímetre = ", t, "cm")
print