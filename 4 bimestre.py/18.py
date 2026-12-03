qtd_funcionarios = int(input("Digite a quantidade de funcionários: "))
soma_salarios = 0

for i in range(qtd_funcionarios):
    nome = input(f"\nNome do {i + 1}º funcionário: ")
    salario = float(input(f"Salário de {nome}: R$ "))
    soma_salarios += salario

    if i == 0:
        maior_salario = salario
        menor_salario = salario
    else:
        if salario > maior_salario:
            maior_salario = salario
        if salario < menor_salario:
            menor_salario = salario

media = soma_salarios / qtd_funcionarios

print(f"\nMédia salarial: R$ {media:.2f}")
print(f"Salário mais alto: R$ {maior_salario:.2f}")
print(f"Salário mais baixo: R$ {menor_salario:.2f}")
