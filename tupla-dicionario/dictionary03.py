cadastro = {}
while True:
    nome = input("Digite um nome para cadastro: ")
    if nome == "":
        break
    
    idade = int(input("Digite a idade:"))
    cidade = input("Digite a cidade:")
    cadastro[nome] = {"idade": idade, "cidade": cidade}
print("Itens cadastrados: ", cadastro)
for nome, dados in cadastro.items():
    print("Nome", nome)
    print("Idade", dados['idade'])
    print("Cidade", dados['cidade'])