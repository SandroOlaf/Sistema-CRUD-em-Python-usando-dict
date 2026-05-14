import os

usuarios = {}

def cadastrar():
    user = input("Digite o Usuário: ")
    key = int(input("Digite sua Senha: "))

    if user in usuarios:
        print("Usuário já cadastrado!")
    else:
        usuarios[user] = key
        print("Usuário Cadastrado!")
    return cadastrar

def login():
    print("LOGIN NO SISTEMA: ")
    login = input("Digite seu Usuário: ")
    key_user = int(input("Digite sua Senha: "))

    if login in usuarios and usuarios[login] == key_user:
        print("Login in sucess!")
    else:
        print("Usuário não Existe!")
    print(usuarios)
    return login

def usuários_cadastrados():
    print("SOMENTE ADMINISTRADOR PODE VER ESSAS INFORMAÇÕES:")
    
    for chave, valor in usuarios.items():
        print("Usuários Cadastrados:")
        print(f"Usuários:{chave}  Senha:{valor} ")

while True:
    print("1 - Cadastrar usuário")
    print("2 - Fazer login")
    print("3 - Mostrar usuários")
    print("4 - Sair")
    
    option = int(input("Digite a opção desejada: "))
    os.system("cls")
    
    if option == 1:
        os.system("cls")
        cadastrar()
        os.system("cls")
    elif option == 2:
        os.system("cls")
        login()
    elif option == 3:
        usuários_cadastrados()
        print()
    elif option == 4:
        os.system("cls")
        print("Fechando Sistema.....")
        break
        