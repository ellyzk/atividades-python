kg_morango = float(input("Quantidade de morangos (Kg): "))
kg_maca = float(input("Quantidade de maçãs (Kg): "))

# Preço do morango
if kg_morango <= 5:
    preco_morango = kg_morango * 2.50
else:
    preco_morango = kg_morango * 2.20

# Preço da maçã
if kg_maca <= 5:
    preco_maca = kg_maca * 1.80
else:
    preco_maca = kg_maca * 1.50

peso_total = kg_morango + kg_maca
valor_total = preco_morango + preco_maca

# Verifica desconto de 10%
if peso_total > 8 or valor_total > 25.00:
    valor_total = valor_total * 0.90

print(f"Valor a ser pago: R$ {valor_total:.2f}")
