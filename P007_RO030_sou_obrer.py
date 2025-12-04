#P007_RO030_sou_obrer.py

hores float(input("hores = "))
preu_hora float(input("preu per hora = "))
reducccions float(input("reduccions = "))

if hores == 40:
    sou_setmana = (preu_hora * hores) - reduccions
    
else:
    sou_setmana = (preu_hora * 40) - reduccions + (1.5 + preu_hora * (hores - 40))
    
print("sou_setmana", sou setmana)
    
