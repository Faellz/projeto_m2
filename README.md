# 📊 Projeto M2 - Pipeline ETL + Dashboard Comercial

## Visão Geral

Este projeto foi desenvolvido como desafio prático de **Engenharia de Dados**, contemplando desde a ingestão de dados brutos até a construção de um dashboard analítico em Streamlit.

A solução segue a arquitetura **Medallion (Bronze / Silver / Gold)**, amplamente utilizada em ambientes corporativos modernos.

---

# Objetivo do Projeto

Construir um pipeline completo capaz de:

- Extrair arquivos CSV brutos
- Tratar e padronizar dados
- Armazenar em PostgreSQL
- Criar camadas analíticas
- Disponibilizar indicadores de negócio via dashboard

---

# Arquitetura de Dados

## Bronze (Raw)

Armazena os dados originais sem alterações.

Tabelas:

- `bronze.fato_vendas`
- `bronze.dim_produto`
- `bronze.dim_filial`

---

## Silver (Trusted)

Camada tratada, enriquecida e padronizada.

Processos realizados:

- Join entre tabelas fato e dimensões
- Tratamento de tipos
- Renomeação de colunas
- Criação de campo mês

Tabela:

- `silver.vendas`

---

## Gold (Business)

Camada agregada pronta para BI e dashboards.

Indicadores:

- Receita mensal
- Market Share
- Volume por Brick
- Performance por categoria

Tabela:

- `gold.vendas_agg`

---

# Tecnologias Utilizadas

- Python
- Pandas
- PostgreSQL
- Psycopg2
- Streamlit
- Plotly
- Logging


---

# Como Executar

1 - Clonar projeto

2 - Criar ambiente virtual

3 - Instalar dependências (requirements.txt)

4 - Configurar PostgreSQL (pgAdmin v9.9+)
    
4.1 - Criar banco: 
    
    CREATE DATABASE projeto_m2;
    
4.2 - Criar schemas:
        
    CREATE SCHEMA bronze;
    CREATE SCHEMA silver;
    CREATE SCHEMA gold;

5 - Executar Pipeline ETL
    
    python -m src.main    

 6 - Executar Dashboard
       
    streamlit run app/dashboard.py    
