"""Olá, (Gabriel) sua compra de (01) qtd do livro

(lógica de programação) por R$(79,30) foi efetuada com sucesso!".

"Olá, (Marcos) você acaba de receber uma comissão de R$(30,00)

pela compra realizada pelo(a) cliente (Gabriel)"."""

g = "gabriel"
f = 1
e = "Logica de programação"
d = 79.30

print(
    f"olá, {g} sua compra de {f:02} qtd do livro {e} por R${d:.2f} foi efetuada com sucesso!"
)


"""Olá, (Marcos) você acaba de receber uma comissão de R$(30,00) 

pela compra realizada pelo(a) cliente (Gabriel)"""


c = "Marcos"
b = 30.00

print(
    f"Ola, {c} voce acaba de receber uma comissao de R${b:.2f} pela compra realizada pelo(a) cliente {g}"
)


"""Seu post com o título ("redes neurais") gerou (32)

compartilhamentos"""

r = "redes neurais"
s = 32

print(f"Seu post com o título {r} gerou {s} compartilhamentos")


x = 5
y = 3
z = x * y
print(z)


x = 5
y = 3
z = x * y

# O {} serve como um "espaço reservado"
print("A multiplicação de {} por {} é {}".format(x, y, z))
