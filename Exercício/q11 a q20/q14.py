
#  Média de Vários Valores: Pergunte quantos números o usuário deseja digitar.
# Use um laço para ler esses números e calcular a média.

num = int(input("Digite quantos números deseja digitar: "))

soma = 0

for i in range(num):
    n = int(input("Digite um número: "))
    soma += n
    3
media = soma / num

print(f"A média dos números é: {media}")