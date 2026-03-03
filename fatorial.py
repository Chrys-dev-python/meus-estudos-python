"""
numero = int(input("Digite um numero: "))
fatorial = 1

if numero < 0:
    print("Não existe fatorial de numero negativo")
elif numero == 0:
    print(f"O fatorial de {numero} eh 1")
else:
    for x in range(1, numero+1):
        fatorial = fatorial*x
    print(f"O fatorial de numero eh {fatorial}")
"""

"""
Numeros Primos

"""
print(30 * "-")

numero = int(input("Insira um numero para descobrir se o mesmo eh primo: "))
if numero > 1:
    for x in range(2, numero):
        if (numero % x) == 0:
            print("Esse numero nao eh um numero primo")
            break
    else:
        print("Esse numero eh um numero primo")
else:
    print("Esse numero nao eh primo: numero menor ou igual a 1")


