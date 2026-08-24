import pandas as pd
import os

print("Iniciando o processo de ETL...")

# 1. Extração (Extract)
df = pd.read_csv("data/dados_brutos_vendas.csv")
print(f"Dados brutos carregados com sucesso. Total de linhas: {len(df)}")

# 2. Transformação (Transform)
df["data_venda"] = pd.to_datetime(df["data_venda"], errors="coerce")
df["data_venda"] = df["data_venda"].dt.strftime("%Y-%m-%d")

# Criando coluna de Faturamento Total
df["faturamento_total"] = df["quantidade"] * df["preco_unitario"]

# Tratamento de valores nulos (se houver)
df.fillna({"produto": "Desconhecido", "regiao": "Nao informada"}, inplace=True)

print("Transformação concluída: Datas padronizadas e faturamento calculado.")

# 3. Carga (Load)
caminho_saida = "data/dados_vendas_tratados.csv"
df.to_csv(caminho_saida, index=False, encoding="utf-8-sig")
print(f"Carga concluída com sucesso! Arquivo limpo salvo em: {caminho_saida}")
