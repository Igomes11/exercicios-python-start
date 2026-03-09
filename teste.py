# Operador condicional (if)

a = float(input("Digite um número: "))
b = float(input("Digite outro número: "))
op = input("Digite qual operação você quer? (+, -, *, /): ")

if op == "+":
    op2 = "soma"
    print("sua escolha foi:", op2, "\nresultado final:",  a + b)
elif op == "-":
    op2 = "subtração"
    print("sua escolha foi", op2, "\nresultado final:", a - b)
elif op == "*":
    op2 = "multiplicação"
    print("sua escolha foi:", op2, "\nresultado final:", a * b)
elif op == "/":
    op2 = "divisão"
    print("sua escolha foi:", op2, "\nresultado final:", a / b)
else:
    print("Operação inválida")


