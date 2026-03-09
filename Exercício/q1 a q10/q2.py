#Maioridade: Leia a idade de uma pessoa e informe se ela é maior ou menor de idade.

idade = int(input("Digite sua idade: "))

if 0 <= idade <= 17:
    print("Você é menor de idade")
elif idade >= 18:
    print("Você é maior de idade")
else:
    print("Idade inválida")
    
