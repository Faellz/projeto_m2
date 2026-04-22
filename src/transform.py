import pandas as pd
import logging

def transform_silver(df_vendas, df_produto, df_filial):
    try:
        logging.info("Transformando dados (Silver)...")

        # Tipagem
        df_vendas['data_venda'] = pd.to_datetime(df_vendas['data_venda'])

        # Join
        df = df_vendas.merge(df_produto, on='id_produto', how='left')
        df = df.merge(df_filial, on='id_filial', how='left')

        # Criar coluna mês
        df['mes'] = df['data_venda'].dt.to_period('M').astype(str)

        return df

    except Exception as e:
        logging.error(f"Erro no Silver: {e}")
        raise