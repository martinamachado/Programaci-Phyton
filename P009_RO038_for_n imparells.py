#P009_RO038_for_n imparells.py
#verificar que la suma dels primers n imparells és igual
from math import *

n = int(input("número d'imparells: "))
suma = 0

for i in range(1,n+1):
    k = (2 * 1) - 1
    suma = suma + k
print("suma = ", suma)
if suma == pow(n,2):
    print("verdader")
else:
    print("fals")
    