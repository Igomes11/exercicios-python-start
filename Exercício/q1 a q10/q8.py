idade = int(input("Digite sua idade: "))

if 0 <= idade <= 12:
    print("Você é da categoria infantil")
elif 13 <= idade <= 17:
    print("Você é da categoria juvenil")
elif 18 <= idade <= 59:
    print("Você é da categoria adulto")
elif idade >= 60:
    print("Você é da categoria idoso")
else:
    print("Idade inválida")