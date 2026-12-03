nomes = []

for i in range(10):
    nome = input(f"Digite o {i + 1}º nome: ")
    nomes.append(nome)

busca = input("\nDigite um nome para buscar: ")

if busca in nomes:
    print("ACHEI")
else:
    print("NÃO ACHEI")
