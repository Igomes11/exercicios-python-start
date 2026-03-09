senha = "IgorGomes"
tentativas = 0

while tentativas < 3:
    senha_digitada = input("Digite a senha: ")
    if senha_digitada == senha:
        print("Acesso permitido!")
        break
    else:
        print("Senha incorreta. Tente novamente.")
        tentativas += 1

if tentativas == 3:
    print("Você excedeu o número máximo de tentativas. Acesso negado.")