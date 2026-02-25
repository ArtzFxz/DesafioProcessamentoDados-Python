vendasBrutas = [
    (101, "Monitor", 5, 1200.0),
    (102, "Mouse", 50, 80.0),
    (103, "Teclado", 8, 150.0),
    (104, "Case", 3, 50.0)
]

# 1️⃣ Estoque baixo
estoqueBaixo = [produto for produto in vendasBrutas if produto[2] < 10]
print("Estoque baixo:", estoqueBaixo)

# 2️⃣ Valor total do inventário
valorTotal = sum(produto[2] * produto[3] for produto in vendasBrutas)
print("Valor total:", valorTotal)

# 3️⃣ Reajuste de preço (10%) com no máximo 2 casas decimais
reajuste = 0.10
vendasAtualizadas = [
    (produto[0], produto[1], produto[2], round(produto[3] * (1 + reajuste), 2))
    for produto in vendasBrutas
]

print("Lista atualizada:", vendasAtualizadas)