
# BIBLIOTECAS ESSENCIAIS

import pandas as pd
import numpy as np
from datetime import datetime

"""
SCRIPT DE ETL E LIMPEZA DE DADOS - EMPRESA ZÉ PEQUENO
Objetivo: Padronizar, sanear e imputar dados de vendas para relatórios gerenciais.
Regras Principais: 
    - Conversão de valores negativos.
    - Imputação de valores padrão para campos vazios (Data, Região, Canal, Produto).
    - Descarte de vendas com valor zero ou fora do range financeiro.
"""

# ============================================================
# 1. CARREGAMENTO DOS DADOS (EXTRATAÇÃO)
#    Objetivo: Importar a base bruta (raw) e registrar o volume inicial.
# ============================================================
caminho_entrada = "C:\\dados_empresa_zp\\dados\\raw\\tabela_vendas_ZePequeno.xlsx"
df = pd.read_excel(caminho_entrada)

total_original = len(df)
print(f"Linhas ANTES da limpeza: {total_original}")

# ============================================================
# 2. SANEAMENTO FINANCEIRO (VALOR_VENDA)
#    Objetivo: Tratar anomalias monetárias.
#    Lógica: Converter negativos em positivos e invalidar zeros/absurdos.
# ============================================================
df = df.dropna(how="all") # Remove linhas onde todas as colunas estão vazias

# Ajuste de sinal: Valores negativos são tratados como erros de entrada e corrigidos
df["Valor_Venda"] = df["Valor_Venda"].abs()

VALOR_MINIMO = 100
VALOR_MAXIMO = 5000

# Filtro de Integridade: Se o valor for 0 ou fora do range aceitável, marcamos para exclusão
df.loc[df["Valor_Venda"] == 0, "Valor_Venda"] = np.nan
df.loc[(df["Valor_Venda"] < VALOR_MINIMO) | (df["Valor_Venda"] > VALOR_MAXIMO), "Valor_Venda"] = np.nan

# ============================================================
# 3. NORMALIZAÇÃO DE TEXTO
#    Objetivo: Eliminar variações de case (MAIÚSCULO/minúsculo) e espaços extras.
# ============================================================
colunas_texto = ["Região", "Canal", "Produto"]
for col in colunas_texto:
    df[col] = df[col].astype(str).str.strip().str.title()
    df[col] = df[col].replace("Nan", np.nan) # Converte o texto 'Nan' gerado pelo astype em nulo real

# ============================================================
# 4. TRATAMENTO DE DICIONÁRIOS E PRECEDÊNCIA
#    Objetivo: Unificar nomes de cidades, corrigir erros de digitação 
#    e aplicar a regra de precedência para produtos mistos.
# ============================================================

# Mapeamento de Produtos: Define qual produto domina em combos de texto
correcao_produto = {
    "Rol": "Rolhas", "Rolhhas": "Rolhas", "Rolha": "Rolhas",
    "Pacoca": "Paçoca", "Paçocca": "Paçoca",
    "Paçoca E Rolha": "Paçoca", "Paçoca E Rolhas": "Paçoca",
    "Rolha E Paçoca": "Rolhas", "Rolhas E Paçoca": "Rolhas"
}
df["Produto"] = df["Produto"].replace(correcao_produto)

# Mapeamento de Região: Converte macro-regiões para cidades sede (Escopo Zé Pequeno)
mapeamento_regiao = {
    "Florianopólis": "Florianópolis", "Florianopolis": "Florianópolis",
    "Joinvile": "Joinville", "Sudeste": "São Paulo", "Norte": "Palmas",
    "Nordeste": "Salvador", "Sul": "Santa Catarina", "Centro-Oeste": "Campo Grande",
    "Centro Oeste": "Campo Grande"
}
df["Região"] = df["Região"].replace(mapeamento_regiao)

# Mapeamento de Canais: Padronização de nomes comerciais
correcao_canal = {
    "E-Commerc": "E-Commerce", "Loja Fisica": "Loja Física", "Loja Fisíca": "Loja Física"
}
df["Canal"] = df["Canal"].replace(correcao_canal)

# ============================================================
# 5. REGRAS DE IMPUTAÇÃO (PREENCHIMENTO AUTOMÁTICO)
#    Objetivo: Garantir que nenhuma linha válida seja descartada por falta de informação básica.
# ============================================================

# Data: Omissões são preenchidas com o primeiro dia do ano corrente
ano_atual = datetime.now().year
data_padrao = pd.to_datetime(f"01/01/{ano_atual}", dayfirst=True)
df["Data"] = pd.to_datetime(df["Data"], errors="coerce").fillna(data_padrao)

# Atribuição de padrões para campos nulos
df["Região"] = df["Região"].fillna("Florianópolis")
df["Canal"] = df["Canal"].fillna("E-Commerce")
df["Produto"] = df["Produto"].fillna("Paçoca")

# ============================================================
# 6. FILTRO DE ESCOPO E CONSOLIDAÇÃO FINAL
#    Objetivo: Restringir os dados apenas às áreas de atuação autorizadas
#    e remover registros que restaram com campos nulos críticos.
# ============================================================
regioes_validas = [
    "Joinville", "Blumenau", "Florianópolis", 
    "São Paulo", "Palmas", "Salvador", 
    "Santa Catarina", "Campo Grande"
]

# Regiões fora da lista (ex: Curitiba) são invalidadas para remoção
df.loc[~df["Região"].isin(regioes_validas), "Região"] = np.nan

# Filtro Final: Remove qualquer linha que possua NaN em colunas essenciais
colunas_essenciais = ["Data", "Região", "Canal", "Produto", "Valor_Venda"]
df_limpo = df.dropna(subset=colunas_essenciais).copy()
df_limpo = df_limpo.reset_index(drop=True)

# ============================================================
# 7. AUDITORIA E RELATÓRIO
#    Objetivo: Apresentar métricas de qualidade do processo de limpeza.
# ============================================================
total_limpo = len(df_limpo)
eliminados = total_original - total_limpo
taxa_descarte = (eliminados / total_original) * 100

print("\n" + "=" * 48)
print("          RELATÓRIO DE LIMPEZA")
print("=" * 48)
print(f"  Linhas originais  : {total_original}")
print(f"  Linhas aprovadas  : {total_limpo}")
print(f"  Linhas removidas  : {eliminados}")
print(f"  Taxa de descarte  : {taxa_descarte:.1f}%")
print("=" * 48)
print(f"  Regiões válidas   : {sorted(df_limpo['Região'].unique())}")
print(f"  Canais válidos    : {sorted(df_limpo['Canal'].unique())}")
print(f"  Produtos válidos  : {sorted(df_limpo['Produto'].unique())}")
print(f"  Período           : {df_limpo['Data'].min().date()} → {df_limpo['Data'].max().date()}")
print(f"  Valor mínimo      : R$ {df_limpo['Valor_Venda'].min():,.2f}")
print(f"  Valor máximo      : R$ {df_limpo['Valor_Venda'].max():,.2f}")
print(f"  Valor médio       : R$ {df_limpo['Valor_Venda'].mean():,.2f}")
print("=" * 48 + "\n")

# ============================================================
# 8. PERSISTÊNCIA DOS DADOS (CARGA)
#    Objetivo: Salvar o resultado final em diferentes formatos e versões.
# ============================================================
pasta_clean = "C:\\dados_empresa_zp\\dados\\clean\\"
agora = datetime.now().strftime("%Y%m%d_%H%M")

# Exportação para Excel e CSV padronizado (UTF-8-SIG para Excel Brasil)
df_limpo.to_excel(f"{pasta_clean}tabela_vendas_ZePequeno_LIMPA.xlsx", index=False)
print(f"Excel salvo : tabela_vendas_ZePequeno_LIMPA.xlsx")

df_limpo.to_csv(f"{pasta_clean}tabela_vendas_ZePequeno_LIMPA.csv", index=False, sep=";", encoding="utf-8-sig")
print(f"CSV  salvo  : tabela_vendas_ZePequeno_LIMPA.csv")

# Arquivo histórico versionado com Timestamp
arquivo_versionado = f"tabela_vendas_ZePequeno_LIMPA_{agora}.xlsx"
df_limpo.to_excel(f"{pasta_clean}{arquivo_versionado}", index=False)
print(f"Versionado  : {arquivo_versionado}")

# FIM DO SCRIPT