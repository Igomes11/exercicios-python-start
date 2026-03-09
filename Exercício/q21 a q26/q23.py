import random
numero_aleatorio = random.randint(1, 100)
num = int(input('Digite um número: '))

while numero_aleatorio:
    if num == numero_aleatorio:
        print('Você acertou!')
        break
    elif num < numero_aleatorio:
        print("Tente um número maior!")
        num = int(input('Digite um número: '))
    elif num > numero_aleatorio:
        print("Tente um número menor!")
        num = int(input('Digite um número: '))
    else: 
        print("Tente novamente!")
        num = int(input('Digite um número: '))