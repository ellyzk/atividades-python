codigo = int(input("Digite o código de usuário: "))

if codigo != 1234:
    print("Usuário inválido!")
else:
    senha = int(input("Digite a senha: "))
    if senha != 9999:
        print("senha incorreta")
    else:
        print("Acesso permitido")
