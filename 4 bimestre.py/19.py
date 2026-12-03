numeros = []

for i in range(10):
    num = int(input(f"Digite o {i + 1}º número inteiro: "))
    numeros.append(num)

media = sum(numeros) / 10
maior = max(numeros)
menor = min(numeros)

print(f"\nMédia: {media:.2f}")
print(f"Maior número: {maior}")
print(f"Menor número: {menor}")
