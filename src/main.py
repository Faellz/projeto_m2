from src.extract import extract_data
from src.transform import transform_silver, transform_gold
from src.load import load_to_postgres


def main():
    
    df_vendas, df_produto, df_filial = extract_data()

    df_silver = transform_silver(df_vendas, df_produto, df_filial)
    df_gold = transform_gold(df_silver)

    load_to_postgres(df_silver, "silver_vendas")
    load_to_postgres(df_gold, "gold_vendas")

if __name__ == "__main__":
    main()