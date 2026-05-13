
#importaçãod e bilbiotecas
import pandas as pd
import numpy as np
from datetime import datetime

caminho= r'dados\nao_processados\tabela_vendas_zp_mai26.xlsx'
df= pd.read_excel(caminho)
print(df.head())


