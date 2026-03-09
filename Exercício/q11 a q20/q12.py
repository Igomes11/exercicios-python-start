# Tabuada: Leia um número e mostre sua tabuada de 1 a 10.

num = int(input("Digite um número: "))

print(f"Tabuada do número {num}:")

for i in range(1, 11):
    resultado = num * i
    print(f"{num} x {i} = {resultado}")