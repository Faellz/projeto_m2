from src.extract import extract_data
from src.transform import transform_silver, transform_gold
from src.load import load_bronze, load_silver, load_gold, truncate_tables

import logging


def main():
    try:
        # configuração do logging
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )
        logging.info("Limpando tabelas...")
        truncate_tables()
        
        logging.info("Iniciando pipeline ETL...")

        # EXTRACT
        df_vendas, df_produto, df_filial = extract_data()
        logging.info("Extração concluída.")

        # BRONZE
        load_bronze(df_vendas, df_produto, df_filial)
        logging.info("Carga Bronze concluída.")

        # SILVER
        df_silver = transform_silver(df_vendas, df_produto, df_filial)
        load_silver(df_silver)
        logging.info("Carga Silver concluída.")

        # GOLD
        df_gold = transform_gold(df_silver)
        load_gold(df_gold)
        logging.info("Carga Gold concluída.")

        logging.info("Pipeline finalizado com sucesso!")

    except Exception as e:
        logging.error(f"Erro no pipeline: {e}")
        raise


if __name__ == "__main__":
    main()