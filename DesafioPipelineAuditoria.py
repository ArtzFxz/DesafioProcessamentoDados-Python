# Desafio: Pipeline de Auditoria para Ciência de Dados

# Contexto: Você atua como Cientista de Dados em uma rede varejista. A empresa
# recebe volumes de vendas de diversas filiais, mas o sistema de coleta é instável,
# gerando "ruídos" (valores negativos ou erros de digitação acima de R$ 10.000,00).
# Sua missão é desenvolver uma ferramenta que receba esses dados, limpe-os e
# gere um relatório de desempenho nominal para a sua gerência.



# 1 -> IDENTIFICAÇÃO E COLETA
nome = input(f"Qual o nome da filial? ")

total = 0
quantidade = 0
valores_vendas = []

while True:
    venda = float(input("Digite o valor da venda (0 para encerrar): "))

    if venda == 0:
        print("=== FINALIZADO ===")
        break

    elif venda < 0:
        print("Valor Inválido")

    else:  # maior que 0
        valores_vendas.append(venda)
        quantidade += 1
    
    print(valores_vendas)


# 2 -> TRATAMENTO DE DADOS (incompleto)
def limpar_vendas(valores_vendas):
    novaLista = []

    if venda > 0 and venda < 10000:
        novaLista.append(venda)
        total += 1
    
    print(novaLista)

# 3 -> PROCESSAMENTO ESTATISTICO
def analisar_dados(novaLista):
    media = sum(novaLista) / len(novaLista)
    print("Retorno estatistico: ", (total, media))

# 4 -> CLASSIFICACÃO DE PERFORMANCE
