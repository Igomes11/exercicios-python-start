# idade = int(input("Digite sua idade: "))

# if 0 <= idade <= 12:
#     print("Você é uma criança")
# elif 13 <= idade <= 17:
#     print("Você é um adolescente")
# elif 18 <= idade <= 59:
#     print("Você é um adulto")
# elif idade >= 60:
#     print("Você é um idoso")
# else:
#     print("Idade inválida")

n1 = float(input("Digite a nota da primeira prova: "))
n2 = float(input("Digite a nota da segunda prova: "))   
n3 = float(input("Digite a nota da terceira prova: "))

media = (n1 + n2 + n3) / 3

if 0.0 <= media < 4.0:
    print(f"Média: {round(media, 2)}, situação: Reprovado")
elif 4.0 <= media < 6.0:
    print(f"Média: {round(media, 2)}, situação: Exame Final")
    n4 = float(input("Digite a nota do exame final: "))
    if n4 >= 6.0:
        print(f"Nota Final: {n4}, situação: Aprovado")
    else:
        print(f"Nota Final: {n4}, situação: Reprovado")
elif 6.0 <= media <= 10.0:
    print(f"Média: {round(media, 2)}, situação: Aprovado")
else:
    print("Nota inválida")

    
