notas = []

for i in range(20):
    nota = float(input(f"Digite a nota do {i + 1}º aluno: "))
    notas.append(nota)

media = sum(notas) / 20
acima_da_media = 0

for nota in notas:
    if nota > media:
        acima_da_media += 1

print(f"\nMédia da turma: {media:.2f}")
print(f"Quantidade de alunos com nota acima da média: {acima_da_media}")
