import psycopg2
import logging

def load_to_postgres(df, table_name):
    try:
        conn = psycopg2.connect(
            dbname="projeto_m2",
            user="postgres",
            password="159632",
            host="localhost",
            port="5432"
        )
        cursor = conn.cursor()

        for _, row in df.iterrows():
            cursor.execute(f"""
                INSERT INTO {table_name} VALUES %s
            """, (tuple(row),))

        conn.commit()
        cursor.close()
        conn.close()

        logging.info(f"Dados carregados na tabela {table_name}")

    except Exception as e:
        logging.error(f"Erro no load: {e}")
        raise