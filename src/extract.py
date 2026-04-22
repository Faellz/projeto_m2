import pandas as pd
import logging

def extract_data():
    try:
        logging.info("Extraindo Dados...")
        
        df_vendas = pd.read_csv("data/fato_vendas.csv")
        df_produto = pd.read_csv("data/dim_produtos.csv")
        df_filial = pd.read_csv("data/dim_filial.csv")
        
        return df_vendas, df_produto, df_filial

    except Exception as e:
        logging.error(f"Erro na extração: {e}")
        raise