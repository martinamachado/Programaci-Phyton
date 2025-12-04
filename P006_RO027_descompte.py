# P006_RO027_descompte.py
preu = float(input("preu: "))
numero_articles = float(input("numero_articles: "))
    
if numero_articles > 4:
    preu = 0.9 * preu
    
total = preu * numero_articles
    
print("total", total)
    
    
