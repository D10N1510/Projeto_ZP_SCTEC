


import pandas as pd

"""
O objetivo hoje é enriquecer nossa tabela, adicionando o nome do vendedor responsável por cada região.

"""


# 1. CARREGANDO OS DADOS
# Primeiro, lemos o arquivo CSV que contém as vendas da Zé Pequeno.
caminho_arquivo = 'C:\\dados_empresa_zp\\dados\\clean\\tabela_vendas_ZePequeno_LIMPA.csv'
df = pd.read_csv(caminho_arquivo, sep=';')

# Antes de criar a nova coluna, vamos dar uma olhada nas regiões presentes na tabela.

print(df["Região"].unique())


# 2. DEFININDO OS RESPONSÁVEIS
# Criamos um "dicionário" que associa cada cidade a um funcionário específico.
# É como uma lista de consulta: se for Joinville, o funcionário é a Ana.

mapeamento_vendedores = {
    'Joinville': 'Anderson Arantes do Nascimento',
    'Blumenau': 'Diego Maradona',
    'Florianópolis': 'Alessandra Negrini',
    'São Paulo': 'Jessé Gomes da Silva Filho',
    'Palmas': 'Michael Jackson',
    'Campo Grande': 'Ramón Valdés',
    'Salvador': 'Ozzy Osbourne',
}

# 3. CRIANDO A NOVA COLUNA
# Usamos a função .map() para criar a coluna 'Funcionarios'.
# O Python vai olhar a 'Região' de cada linha e escrever o nome correspondente.
df['Funcionarios'] = df['Região'].map(mapeamento_vendedores)

# 4. ORGANIZANDO A ORDEM DAS COLUNAS
# Queremos que a coluna 'Funcionarios' apareça logo após a 'Data'.
# Vamos listar as colunas na ordem que desejamos.
colunas_ordenadas = [
    'Data', 
    'Funcionarios', 
    'Região', 
    'Canal', 
    'Produto', 
    'Valor_Venda'
]
df = df[colunas_ordenadas]


# Exibindo as primeiras linhas para verificar se a nova coluna foi criada corretamente.

print(df.head())

# 5. SALVANDO O TRABALHO
# Agora exportamos o resultado em dois formatos comuns no dia a dia: CSV e Excel.
df.to_csv('C:\\dados_empresa_zp\\dados\\clean\\tipo_csv\\tabela_vendas_ZePequeno_funcionarios.csv', index=False)
df.to_excel('C:\\dados_empresa_zp\\dados\\clean\\tipo_xlsx\\tabela_vendas_ZePequeno_funcionarios.xlsx', index=False)

print("Sucesso! Os novos arquivos foram gerados com a coluna de Funcionários.")

# FIM DO SCRIPT

