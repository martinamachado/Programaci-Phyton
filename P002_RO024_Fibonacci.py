# P002_RO024_Fibonacci amb variable intermitja.py

anterior = 0 
fibonacci = 1
maxim = 100

print("Sèrie de Fibonacci dels ", maxim, "primer nombres\n")
print(0, fibonacci, end = " ")
      
    

while fibonacci < maxim:
    x = fibonacci # x -- variable intermitja
    fibonacci = fibonacci + anterior
    anterior = x
    print (fibonacci, end = " ")
    
anterior = 0
fibonacci = 1
maxim = 100
fibonacci_seguent = 1

print("Sèrie de Fibonacci dels ", maxim, "primer nombres\n")
print(0, fibonacci, end = " ")
      
    

while fibonacci < maxim:
    x = fibonacci # x -- variable intermitja
    fibonacci = fibonacci + anterior
    anterior = x
    print (fibonacci)
    
    
      