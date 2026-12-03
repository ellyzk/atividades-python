A = []
M = []

for i in range(10):
    num = float(input(f"Digite o {i + 1}º número do vetor A: "))
    A.append(num)

X = float(input("\nDigite o valor multiplicador X: "))

for num in A:
    M.append(num * X)

print("Vetor M resultante:", M)
