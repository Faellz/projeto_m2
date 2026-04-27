import psycopg2
import logging


def conectar():
    return psycopg2.connect(
        dbname="projeto_m2",
        user="postgres",
        password="159632",
        host="localhost",
        port="5432"
    )


def truncate_tables():
    try:
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            TRUNCATE TABLE
                bronze.fato_vendas,
                bronze.dim_produto,
                bronze.dim_filial,
                silver.vendas,
                gold.vendas_agg;
        """)

        conn.commit()
        cursor.close()
        conn.close()

        logging.info("Tabelas limpas com sucesso.")

    except Exception as e:
        logging.error(f"Erro ao limpar tabelas: {e}")
        raise


def load_to_postgres(df, table_name):
    try:
        conn = conectar()
        cursor = conn.cursor()

        columns = ', '.join(df.columns)
        values = ', '.join(['%s'] * len(df.columns))

        query = f"""
            INSERT INTO {table_name} ({columns})
            VALUES ({values})
        """

        for _, row in df.iterrows():
            cursor.execute(query, tuple(row))

        conn.commit()
        cursor.close()
        conn.close()

        logging.info(f"Dados carregados na tabela {table_name}")

    except Exception as e:
        logging.error(f"Erro no load ({table_name}): {e}")
        raise

    
# Carregando dados raw [BRONZE]
def load_bronze(df_vendas, df_produto, df_filial):
    load_to_postgres(df_vendas, "bronze.fato_vendas")
    load_to_postgres(df_produto, "bronze.dim_produto")
    load_to_postgres(df_filial, "bronze.dim_filial")
    

# Carregar no tratamento [SILVER]
def load_silver(df_silver):
    load_to_postgres(df_silver, "silver.vendas")    
    

# Carregar [GOLD]
def load_gold(df_gold):
    load_to_postgres(df_gold, "gold.vendas_agg")       