import csv

# 1. Dados brutos simulados
dados_brutos = [
    ["  ana souza ", "150.50", "2026-12-17"],
    ["CARLOS LIMA", "89.90", "2026-12-17"],
    ["  mariana costa", "230.00", "2026-12-16"],
]

# 2. Transformação (limpeza e padronização) e Carga em arquivo CSV
with open("vendas_tratadas.csv", mode="w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["cliente", "valor", "data"])  # Cabeçalho

    for linha in dados_brutos:
        cliente = linha[0].strip().title()
        valor = float(linha[1].strip())
        data = linha[2].strip()
        escritor.writerow([cliente, valor, data])

print("Pipeline concluído! Arquivo vendas_tratadas.csv gerado com sucesso.")
