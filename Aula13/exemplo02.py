#import polars as pl 
import pandas as pd 
from datetime import datetime
#pip install fastparquet p/ rodar no pandas

#Dados parquet
try:
    inicio = datetime.now()
    print('Lendo arquivo parquet')
    df_bolsa_familia = pd.read_parquet('bolsa_familia.parquet')

    print(df_bolsa_familia.head())

    fim = datetime.now()
    print(f' Tempo de execução, {fim - inicio}')

except Exception as e:
    print(f'Erro ao obter dados parquet')