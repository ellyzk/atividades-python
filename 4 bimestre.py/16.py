soma_positivos = 0
qtd_negativos = 0

for i in range(50):
    valor = int(input(f"Digite o {i + 1}º valor inteiro: "))
    if valor > 0:
        soma_positivos += valor
    elif valor < 0:
        qtd_negativos += 1

print(f"Soma dos números positivos: {soma_positivos}")
print(f"Quantidade de valores negativos: {qtd_negativos}")
