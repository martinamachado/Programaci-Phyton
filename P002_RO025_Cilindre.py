# P002_RO025_Cilindre.py

pi = 3.1416

radi = int(input("radi = "))
altura = int(input("altura = "))

print("Àrea i volum d'un clindre. Dades en cm")
#volum = pi * radi * radi * altura
volum = pi * pow(radi,2) * altura

print("volum = ", volum, "cm3")