from datetime import date

codigo = int(input("Número do empregado (código): "))
ano_nascimento = int(input("Ano de nascimento: "))
ano_ingresso = int(input("Ano de ingresso na empresa: "))

ano_atual = date.today().year
idade = ano_atual - ano_nascimento
tempo_trabalho = ano_atual - ano_ingresso

print(f"Idade: {idade} anos")
print(f"Tempo de trabalho: {tempo_trabalho} anos")

if idade >= 65 or tempo_trabalho >= 30 or (idade >= 60 and tempo_trabalho >= 25):
    print("Requerer aposentadoria")
else:
    print("Não requerer")
