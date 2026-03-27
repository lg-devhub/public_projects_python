estudante = {
    
    'João': {
        'idade': 18,
        'cidade': 'São Paulo',
        'notas': [7.5, 8.0, 9.0]
    },
    'Maria': {
        'idade': 20,
        'cidade': 'Rio de Janeiro',
        'notas': [6.5, 7.0, 8.5]
    },
    'Pedro': {
        'idade': 27,
        'cidade': 'Belo Horizonte',
        'notas': [6.5, 7.0, 8.5]
    }
}




for chave, dados in estudante.items():
    print(chave, "->", dados)

for aluno, info in estudante.items():
    print("="*50)
    print(aluno, ":")
    print("Idade: ", info['idade'])
    print("Cidade: ", info['cidade'])
    print("Notas: ", info['notas'])
    print("Média: ", sum(info['notas']) / len(info['notas']))
    if sum(info['notas']) / len(info['notas']) >= 7:
        print("Situação: Aprovado")
    else:
        print("Situação: Reprovado")

def acrescentarAluno():
    novoAluno = input("Digite o nome do novo aluno:")
    novaIdade = int(input("Apresente a idade"))
    novaCidade = input("Apresente sua cidade: ")
    novaNota1 = int(input("Apresente a primeira nota"))
    novaNota2 = int(input("Apresente a segunda nota"))
    novaNota3 = int(input("Apresente a terceira nota"))

    estudante['novoAluno'] = novoAluno
    novoAluno = {
        'idade': novaIdade,
        'cidade': novaCidade,
        'notas': [novaNota1, novaNota2, novaNota3]
    }

