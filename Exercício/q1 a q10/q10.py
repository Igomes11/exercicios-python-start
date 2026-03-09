#Dia da Semana: Leia um número de 1 a 7 e informe o dia correspondente. Caso esteja fora da faixa, informe erro.

diaSemana = int(input("Digite um número de 1 a 7: "))

if diaSemana == 1:
    print("Domingo")
elif diaSemana == 2:
    print("Segunda-feira")
elif diaSemana == 3:
    print("Terça-feira")
elif diaSemana == 4:
    print("Quarta-feira")
elif diaSemana == 5:
    print("Quinta-feira")
elif diaSemana == 6:
    print("Sexta-feira")
elif diaSemana == 7:
    print("Sábado")
else:
    print("Número inválido")