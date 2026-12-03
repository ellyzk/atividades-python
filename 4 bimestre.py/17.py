soma_idade_baixos = 0
qtd_baixos = 0

soma_altura_velhos = 0
qtd_velhos = 0

for i in range(45):
    print(f"\n--- Aluno {i + 1} ---")
    idade = int(input("Idade: "))
    altura = float(input("Altura (em metros, ex: 1.75): "))

    if altura < 1.70:
        soma_idade_baixos += idade
        qtd_baixos += 1

    if idade > 20:
        soma_altura_velhos += altura
        qtd_velhos += 1

if qtd_baixos > 0:
    print(f"\nIdade média dos alunos com menos de 1,70m: {soma_idade_baixos / qtd_baixos:.1f} anos")
else:
    print("\nNenhum aluno tem menos de 1,70m.")

if qtd_velhos > 0:
    print(f"Altura média dos alunos com mais de 20 anos: {soma_altura_velhos / qtd_velhos:.2f}m")
else:
    print("Nenhum aluno tem mais de 20 anos.")
