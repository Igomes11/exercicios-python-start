# soma = 0

# for i in range (0, 51, 2):

#     soma = soma + i

#     print(soma)

# palavra = input("Digite uma palavra: ")

# for letra in palavra:
#     print(letra)
#     if letra == "t":
#         print("Achou a letra T")

# Loop infinito no for

# lista = [1]
# for i in lista:
#     print(i)
#     lista.append(i + 1)


#For aninhado:

# for num1 in range (1, 5):
#     print(num1)
#     print("--------")
    
#     for num2 in range(0, 3):
#         print(num2)
#         print()

# num1 = int(input("Digite um número: "))
# num2 = int(input("Digite outro número: "))
# contPar = 0
# contImpar = 0

# for i in range(num1, num2 + 1):
#     if i % 2 == 0:
#         contPar += 1
#         print(i)
        
#     else:
#         contImpar += 1
#         print(f"{i}, Número ímpar")
        
# print(f"Quantidade de números pares: {contPar}")
# print(f"Quantidade de números ímpares: {contImpar}")

numeros = []

n = int(input("Quantos números deseja digitar? "))

for i in range(n):
    usuario_numero = int(input(f"Digite o {i+1}º número: "))
    if usuario_numero not in numeros:
        numeros.append(usuario_numero)
    else:
        print('Numero repetido!')
    
print('\nNUMEROS NEGATIVOS:')

for numero in numeros:
    if numero < 0:
        print(numero)

    