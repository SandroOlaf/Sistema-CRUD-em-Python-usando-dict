# Desafios de dict (Dicionários) em Python 🐍
# 1. Criando um dicionário

# Crie um dicionário chamado pessoa contendo:
pessoa = {
    'nome': 'Jonas',
    'idade': 25,
    'cidade': 'Espirito Santo'
    }
# nome
# idade
# cidade

print(f"{pessoa['nome']} tem {pessoa['idade']} e mora no {pessoa['cidade']}")

# 2. Acessando valores

# Crie um dicionário:
# Mostre apenas:

# marca
# modelo

carro = {
    "marca": "Toyota",
    "modelo": "Corolla",
    "ano": 2022
}

print(f"Marca: {carro['marca']} e Modelo: {carro['modelo']}")

# 3. Alterando valores

# Crie um dicionário com:

# Depois:

# altere o preço para 4000
# mostre o dicionário atualizado

produto = {
    "nome": "Notebook",
    "preco": 3500
}

novo_preco = produto['preco'] = 4000

print(produto)

# 4. Adicionando novos dados

# Crie um dicionário chamado aluno.
# Adicione depois:

# nome
# nota
# turma
print()
aluno = { 
    "nome": " ",
    "nota": " ",
    "turma": " "
} #Jeito inicial feito

aluno = {}

aluno["nome"] = "Hernandes"
aluno["nota"] = 76
aluno["turma"] = "TURMA B"

print(aluno)

# 5. Removendo itens

# Crie:
usuario = {
    "nome": "Carlos",
    "idade": 30,
    "senha": 1234
}

del usuario["senha"]
print(usuario)

# 7. Sistema de login com dict 🔐

usuarios = {
    "admin": 1234,
    "sandro": 789,
    "emilin": 654
}

while True:
    print("CADASTRANDO NOVO USUÁRIO NO SISTEMA: ")

    cadastrar_usuário = input("Cadastrar Usuário: ")
    cadastrar_senha = int(input("Cadastrar Senha: "))

    if cadastrar_usuário in usuarios:
        print("Usuário já existe!")
    else:
        usuarios[cadastrar_usuário] = cadastrar_senha
    print("Usuário cadastrado!")
    print(usuarios)

    print("LOGIN NO SISTEMA: ")
    login = input("Digite seu Usuário: ")
    key = int(input("Digite sua Senha: "))

    if login in usuarios and usuarios[login] == key:
        print("Login in sucess!")
    else:
        print("Usuário não Existe!")
    print(usuarios)

# 8. Percorrendo dicionário
# Mostre todos os dados usando:

pessoa = {
    "nome": "Sandro",
    "idade": 26,
    "cidade": "Rio de Janeiro"
}

for valor, chave in pessoa.items():
    print(f"{chave}: {valor}")

# 9. Mini estoque 📦

# Crie um dicionário com produtos e quantidades.

# Exemplo:

estoque = {
    "Notebook": 10,
    "Mouse": 25,
    "Teclado": 15
}

estoque["Mouse"] = 89 
estoque["Macbook"] = 6700
print("HOPESTORE - ESTOQUE LOJA: ")
for chave, valor in estoque.items():
    print(f"Produto:{chave} - Preço: R${valor},00")


