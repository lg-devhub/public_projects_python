agenda = {}
while True:
    nome = input("Digite um nome para cadastro: ")
    if nome == "":
        break
    telefone = input("Digite o telefone")
    agenda[nome] = telefone

while True:
    pesquisa = input("Digite um nome para buscar: ")
    if pesquisa == "":
        break
    if pesquisa in agenda:
        print("Telefone de", pesquisa, ":", agenda[pesquisa])
    else:
        print("Nome não encontrado.")

