# Criando a lista com 10 números digitados pelo usuário
numeros = []
print("Digite 10 números inteiros:")
for i in range(10):
    num = int(input(f"Número {i+1}: "))
    numeros.append(num)

# Nova lista para armazenar apenas os pares
pares = []

# Percorre a lista original verificando se é par
for num in numeros:
    if num % 2 == 0:
        pares.append(num)

print(f"\nLista completa: {numeros}")
print(f"Apenas os números pares: {pares}")
