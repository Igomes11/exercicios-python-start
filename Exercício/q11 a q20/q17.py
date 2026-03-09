num = int(input("Digite um número: "))

pares = []
impares = []

for i in range(0, num + 1):
    if i % 2 == 0:
        pares.append(i)
    else:
        impares.append(i)
        
print(f"Qtd de números pares: {len(pares)}")
print(f"Números pares: {pares}")
print(f"Qtd de números ímpares: {len(impares)}")
print(f"Números ímpares: {impares}")