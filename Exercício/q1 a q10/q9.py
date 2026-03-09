#Número Positivo, Negativo ou Zero: Leia um número e classifique-o.

num = float(input("Digite um número: "))

if num < 0:
    print("O número é negativo")
elif num > 0:
    print("O número é positivo")
else:
    print("O número é zero")
    
