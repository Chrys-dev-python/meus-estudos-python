"""
O Desafio: "Sistema de Gestão de Membros/Alunos" 🎓
Esqueça o jogo de adivinhação. Vamos simular um problema real de uma empresa: Gerenciar uma lista de pessoas.
O que o seu código deve ter:
Uma Lista Principal: Onde todos os cadastros serão salvos.
Um Loop while True: Para o sistema ficar rodando até você mandar parar.
Menu de Opções:
1 - Adicionar Pessoa (pede nome, idade e curso/cargo).
2 - Listar todos (usa um for para mostrar quem está cadastrado).
3 - Buscar por nome (usa um if dentro do for para achar alguém específico).
4 - Sair.
Por que esse projeto é o "divisor de águas"?
Dicionário dentro de Lista: Você vai criar um dicionário para cada pessoa e dar um .append() na lista.
Busca Logica: Você vai treinar como "varrer" uma lista atrás de uma informação (o que um banco de dados faz).
Tratamento de Erros: Você pode usar o try/except que te mostrei para garantir que ninguém digite letras na idade."""



treco = 1234

ficha = []
def cadastro():

    nome = input("Qual o seu nome? ")
    idade = input("Qual sua idade? ")
    curso = input("Qual o curso? ")

    estudante = {
    "nome": nome,
    "idade": idade,
    "curso": curso
    }

    ficha.append(estudante)

    return estudante


def busca():
    nome = input("Digite o primeiro nome: ")
    for x in ficha:
        if nome == x["nome"]:
            print(x)





while treco > 0:
    print("Busca, Cadastro ou Sair: ")
    opcao = input("Digite uma das opções:").lower()
    if opcao == "busca":
        busca()
    elif opcao == "cadastro":
        cadastro()
    elif opcao == "sair":
        break
    else:
        print("opaçao invalida!")
        break




