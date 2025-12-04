#P026_RO071_exercici3
x = int(input("artícles= "))

ingres = 2.4 * x
cost = 50 + 2 * x
benefici = ingres - cost
    
print("l'ingres d'aquest mes ha estat de", ingres, "euros")
print("el cost d'aquest mes ha estat de", cost, "euros")
print("el benefici que obtindrem aquest mes es de", benefici, "euros")

if ingres == cost:
    print("per que els costos igualin als ingresos:")
    print("el nomrbe d'articles venuts és de 125")    
    