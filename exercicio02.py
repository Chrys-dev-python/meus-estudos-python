"""idade = input("Qual sua idade? ")

if (float(idade)) < 16:
    print("Menor")
elif (float(idade)) <= 18:
    print("Emancipado")
#elif (float(idade)) > 18:
else:
    print("Maior")
"""

"""
idade = float(input("Qual sua idade? "))

if idade >= 5 and idade <= 7:
    print("Infantil A")
elif idade >= 8 and idade <= 10:
    print("Infantil B")
elif idade >= 11 and idade <= 13:
    print("Juvenil A")
elif idade >= 14 and idade <= 17:
    print("Juvenil B")
else:
    print("Voce nao pertence a nenhum grupo.")

"""

soma = 0
for i in range(1, 6):
    num = int(input(f"Digite o {i}° numero: "))
    soma = soma + num
print(f"A soma de tudo eh: {soma}")