vendasBrutas = [(101, "Monitor", 5, 1200.0), (102, "Mouse", 50, 80.0), (103,
"Teclado", 8, 150.0), (104, "Case", 3, 50.0)]

estoqueBaixo = [produto for produto in vendasBrutas if produto[2] < 10]
print(estoqueBaixo)

valorTotal = sum(produto[2] * produto[3] for produto in vendasBrutas)
print(valorTotal)