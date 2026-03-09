nota = float(input('Digite uma nota: '))

while nota < 0 or nota > 10:
    print('Nota inválida. Digite uma nota entre 0 e 10.')
    nota = float(input('Digite uma nota: '))

print(f'Nota válida: {nota}')