nome = input("Digite seu nome (mais de 3 caracteres): ")
while len(nome) <= 3:
    nome = input("Nome inválido! Digite um nome com mais de 3 caracteres: ")

idade = int(input("Digite sua idade (entre 0 e 150): "))
while idade < 0 or idade > 150:
    idade = int(input("Idade inválida! Digite uma idade entre 0 e 150: "))

salario = float(input("Digite seu salário (maior que zero): "))
while salario <= 0:
    salario = float(input("Salário inválido! Digite um valor maior que zero: "))

sexo = input("Digite seu sexo ('f' ou 'm'): ").lower()
while sexo not in ['f', 'm']:
    sexo = input("Sexo inválido! Digite 'f' ou 'm': ").lower()

estado_civil = input("Digite seu estado civil ('s', 'c', 'v', 'd'): ").lower()
while estado_civil not in ['s', 'c', 'v', 'd']:
    estado_civil = input("Estado civil inválido! Digite 's', 'c', 'v' ou 'd': ").lower()

print("\nDados validados com sucesso!")
