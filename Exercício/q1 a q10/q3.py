# Comparação de Dois Números: Leia dois números e informe qual é o maior, ou se são iguais.

num1 = int(input("Digite um número: "))
num2 = int(input("Digite outro número: "))

if num1 > num2:
    print("O número", num1, "é maior que o número", num2)
elif num2 > num1:
    print("O número", num2, "é maior que o número", num1)
else:
    print("Os números são iguais")