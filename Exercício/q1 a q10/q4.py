# #Classificação de Nota: Leia uma nota de 0 a 10 e informe:
# o Aprovado (≥ 7)
# o Recuperação (≥ 5 e < 7)
# o Reprovado (< 5)

nota = float(input("Digite a nota do aluno: "))

if 0.0 <= nota < 5:
    print("Reprovado")
elif 5 <= nota < 7:
    print("Recuperação")
elif 7 <= nota <= 10:
    print("Aprovado")
else:
    print("Nota inválida")