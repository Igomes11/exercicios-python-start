# #Contar Divisores

# num = int(input("Digite um número: "))

# divisores = 0

# for i in range(1, num + 1):
#     if num % i == 0:
#         divisores += 1
        
# print(f"O número {num} tem {divisores} divisores.")


num = int(input("Digite um número: "))


divisores = []

for i in range(1, num + 1):
    if num % i == 0:
        divisores.append(i)
        
        
print(f"O número {num} tem {len(divisores)} divisores.")
print(f"Essas são os seguintes divisores: {divisores}.")