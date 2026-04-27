import pandas as pd
import logging
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

def extract_data():
    try:
        logging.info("Extraindo Dados...")

        caminho_vendas = os.path.join(BASE_DIR, "data", "raw", "fato_vendas.csv")
        caminho_produto = os.path.join(BASE_DIR, "data", "raw", "dim_produto.csv")
        caminho_filial = os.path.join(BASE_DIR, "data", "raw", "dim_filial.csv")

        df_vendas = pd.read_csv(caminho_vendas)
        df_produto = pd.read_csv(caminho_produto)
        df_filial = pd.read_csv(caminho_filial)

        # print(df_vendas.columns.tolist())
        # print(df_produto.columns.tolist())
        # print(df_filial.columns.tolist())
        
        
        # Renomear colunas
        df_vendas = df_vendas.rename(columns={
            "data": "data_venda",
            "produto_id": "id_produto",
            "filial_id": "id_filial",
            "receita": "valor_total"
        })
        
        df_produto = df_produto.rename(columns={
            "produto_id": "id_produto"
        })

        df_filial = df_filial.rename(columns={
            "filial_id": "id_filial"
        })


        # Ajustar tipos numéricos
        df_vendas["volume"] = pd.to_numeric(df_vendas["volume"], errors="coerce")
        df_vendas["preco_unitario"] = pd.to_numeric(df_vendas["preco_unitario"], errors="coerce")
        df_vendas["valor_total"] = pd.to_numeric(df_vendas["valor_total"], errors="coerce")

        df_vendas = df_vendas.dropna()
        
        logging.info("Arquivos carregados com sucesso.")

        return df_vendas, df_produto, df_filial

    except Exception as e:
        logging.error(f"Erro na extração: {e}")
        raise