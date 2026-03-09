num = int(input('Digite um número: '))

for i in range(num, 0, -1):
    if num % 1 == 0 or num / num == 1:
        print(f'O número {num} é primo.')
        break
    else:
        print(f'O número {num} não é primo.')
        break

#numeros primos

# num = int(input('Digite um número: '))

# primo = True

# for i in range(2, num):
#     if num % i == 0:
#         primo = False
#         break

# if primo:
#     print(f'O número {num} é primo.')
# else:
#     print(f'O número {num} não é primo.')