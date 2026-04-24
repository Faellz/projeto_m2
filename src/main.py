from src.extract import extract_data
from src.transform import transform_silver, transform_gold
from src.load import load_bronze, load_silver, load_gold


def main():

    # Extraindop
    df_vendas, df_produto, df_filial = extract_data()

    # Carregando raw [Bronze]
    load_bronze(df_vendas, df_produto, df_filial)

    # Carrregando tratamento [Silver]
    df_silver = transform_silver(df_vendas, df_produto, df_filial)
    load_silver(df_silver)

    # Carregando agregação [Gold]
    df_gold = transform_gold(df_silver)
    load_gold(df_gold)

if __name__ == "__main__":
    main()