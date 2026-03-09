# Validação de Login: Compare usuário e senha digitados com valores pré-definidos. Informe se o acesso foi permitido ou negado.

login1 = input("Digite seu login: ")

if login1 == "admin":
    senha1 = input("Digite sua senha: ")
    if senha1 == "admin123":
        print("Acesso permitido")
    else:
        print("Acesso negado, login ou senha inválidos")
else:
    print("Login inválido")