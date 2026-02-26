# Desafio: Pipeline de Auditoria para Ciência de Dados

# Contexto: Você atua como Cientista de Dados em uma rede varejista. A empresa
# recebe volumes de vendas de diversas filiais, mas o sistema de coleta é instável,
# gerando "ruídos" (valores negativos ou erros de digitação acima de R$ 10.000,00).
# Sua missão é desenvolver uma ferramenta que receba esses dados, limpe-os e
# gere um relatório de desempenho nominal para a sua gerência.


# 1 -> IDENTIFICAÇÃO E COLETA
nome = input("Qual o nome da filial? ")

valores_vendas = []

while True:
    venda = float(input("Digite o valor da venda (0 para encerrar): "))

    if venda == 0:
        print("=== FINALIZADO ===")
        break

    elif venda < 0:
        print("Valor Inválido")

    else:
        valores_vendas.append(venda)

    print(valores_vendas)


# 2 -> TRATAMENTO DE DADOS
def limpar_vendas(valores_vendas):
    novaLista = []

    for venda in valores_vendas:
        if venda > 0 and venda < 10000:
            novaLista.append(venda)

    return novaLista


# 3 -> PROCESSAMENTO ESTATISTICO
def analisar_dados(novaLista):
    if len(novaLista) == 0:
        return (0.0, 0.0)

    total = sum(novaLista)
    media = total / len(novaLista)

    return (total, media)


# 4 -> CLASSIFICAÇÃO DE PERFORMANCE
def definir_status(media):
    if media > 5000:
        return "Alta Performance"
    elif 2000 <= media <= 5000:
        return "Performance Estável"
    else:
        return "Performance Crítica"


# EXECUÇÃO
vendas_limpas = limpar_vendas(valores_vendas)

total, media = analisar_dados(vendas_limpas)

status = definir_status(media)


# 5 -> RELATORIO DE SAIDA (EXIBIÇÃO)

print("\n===================")
print(f"RELATÓRIO DE DESEMPENHO - {nome}")
print("===================")

print(f"Status de Performance: {status}")
print(f"Faturamento Total: R$ {total:.2f}")
print(f"Média das Vendas: R$ {media:.2f}")

print("\nVendas Válidas Consideradas:")

for i, venda in enumerate(vendas_limpas, start=1):
    print(f"{i}. R$ {venda:.2f}")

print("===================")