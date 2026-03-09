# import os

# resposta = "s"

# while resposta.lower() == "s":
#     num1 = float(input("Digite um número: "))
#     num2 = float(input("Digite outro número: "))
    
#     soma = num1 + num2
#     print(f"A soma dos números é: {soma}")
    
#     resposta = input('Deseja continuar? (s: sim / qualquer outra tecla: não) ')
    
#     os.system("cls")
    
    
qtdNotas = int(input("Digite a quantidade de notas que quer inserir: "))
soma = 0

for _ in range(qtdNotas):
    nota = float(input("Digite a nota: "))
    soma += nota
if qtdNotas > 0:
        
        media = soma/qtdNotas
        print(media)
else:
        print("Quantidade de notas inválida.")