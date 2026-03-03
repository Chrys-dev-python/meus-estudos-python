"""usuario = []

for i in range(3):
    cadastro = {
        "nome": input("nome: "),
        "idade": input("idade: "),
        "cidade": input("cidade: ")
    }
    usuario.append(cadastro)
print(usuario)
"""


def par_impar():
    numero = int(input("Digite um numero: "))
    if (numero % 2) == 0:
        return "Numero par"
    elif (numero % 2) == 1:
        return "Numero impar"
    

print(par_impar())
