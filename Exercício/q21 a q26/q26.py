#Criação de Senha Segura: Solicite uma senha até que ela tenha:


while True:
    senha = input("Crie sua senha: ")

    # Verificação das condições
    tamanho = len(senha) >= 6
    numero = any(char.isdigit() for char in senha)
    letra = any(char.isalpha() for char in senha)

    if tamanho and numero and letra:
        print("Senha criada com sucesso!")
        break
    else:
        print("Senha inválida. Certifique-se de que ela tenha:")
        print("- No mínimo 6 caracteres")
        print("- Pelo menos 1 número")
        print("- Pelo menos 1 letra\n")