# Temperatura da Água: Leia uma temperatura e informe se a água estaria:
# o Sólida (≤ 0)
# o Líquida (entre 0 e 100)
# o Gasosa (> 100)

temp = float(input("Digite a temperatura em graus Celsius: "))

if temp < 0:
    print("A água está sólida")
    
elif 0 <= temp <= 100:
    print("A água está líquida")
    
else:
    print("A água está gasosa")