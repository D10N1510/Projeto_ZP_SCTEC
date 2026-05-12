# 📦 Vendas Zé Pequeno — Limpeza e Análise de Dados

Projeto de tratamento e análise da base de vendas do Zé Pequeno,
desenvolvido como material didático para capacitação da equipe em Python + Pandas.

---

## 🗂️ Estrutura do projeto

vendas-ze-pequeno/ 
│
├── tabela_vendas_ZePequeno.xlsx ← base original (bruta)
├── limpeza_vendas.py ← script principal de limpeza
├── tabela_vendas_ZePequeno_LIMPA.xlsx ← base tratada (gerada pelo script) 
├── tabela_vendas_ZePequeno_LIMPA.csv ← base tratada em CSV
├── .gitignore ← arquivos ignorados pelo Git
└── README.md ← este arquivo

---

## 🧹 O que o script faz

A base original continha os seguintes problemas identificados:

| Problema              | Exemplos reais encontrados                                      |
|-----------------------|-----------------------------------------------------------------|
| Texto em caixa mista  | `BLUMENAU`, `joinvile`, `florianopolis`, `E-COMMERCE`          |
| Erros de digitação    | `Rol`, `Rolhhas`, `Paçocca`, `Pacoca`, `E-Commerc`             |
| Valores negativos     | `-1780`, `-2200`, `-930`, `-500`, `-150`                        |
| Valores zerados       | `0.00` em vários registros de Valor_Venda                      |
| Valores absurdos      | `999999`, `123456`, `99999`                                     |
| Valores irrisórios    | `1.00`, `2.00`, `3.00`, `5.00`, `7.00`                         |
| Campos vazios         | `NaN` em Região, Canal, Produto e Valor_Venda                  |
| Datas inválidas       | `01eiro/2025`, `2025/01`, `13/2025`, `00/2025`                 |
| Regiões fora do escopo| `Sudeste`, `Norte`, `Nordeste`, `Sul`, `Rio de Janeiro`, `Curitiba`, `Centro-Oeste`, `São Paulo` |
| Dois produtos na célula | `Paçoca e Rolha`, `Paçoca e Rolhas`                          |
| Linhas totalmente vazias | linhas com tudo `NaN`                                       |

### Etapas de limpeza aplicadas

1. Remover linhas 100% vazias
2. Padronizar texto — strip + title case
3. Corrigir erros de digitação em Produto
4. Corrigir erros de digitação em Região
5. Corrigir erros de digitação em Canal
6. Remover regiões fora do escopo do Zé Pequeno
7. Tratar datas inválidas com `pd.to_datetime(errors="coerce")`
8. Remover valores negativos, zerados, irrisórios e absurdos
9. Remover linhas com NaN nas colunas essenciais
10. Resetar o índice

---

## ✅ Regiões, canais e produtos válidos após limpeza

| Campo   | Valores aceitos                              |
|---------|----------------------------------------------|
| Região  | Joinville, Blumenau, Florianópolis           |
| Canal   | E-commerce, Loja Física                      |
| Produto | Paçoca, Rolhas                               |

---

## 💰 Regra de validação de Valor_Venda

| Regra           | Valor         |
|-----------------|---------------|
| Mínimo aceito   | R$ 100,00     |
| Máximo aceito   | R$ 5.000,00   |
| Negativos       | Descartados   |
| Zeros           | Descartados   |

---

## 🛠️ Como rodar o projeto

### 1. Clone o repositório


bash
Copiar

git clone https://github.com/seu-usuario/vendas-ze-pequeno.git
cd vendas-ze-pequeno




### 2. Crie e ative um ambiente virtual (recomendado)


bash
Copiar

# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate




### 3. Instale as dependências


bash
Copiar

pip install pandas openpyxl




### 4. Execute o script


bash
Copiar

python limpeza_vendas.py




### 5. Confira os arquivos gerados

Após a execução, os seguintes arquivos serão criados na mesma pasta:

- `tabela_vendas_ZePequeno_LIMPA.xlsx`
- `tabela_vendas_ZePequeno_LIMPA.csv`
- `tabela_vendas_ZePequeno_LIMPA_YYYYMMDD_HHMM.xlsx` (versionado)

---

## 📊 Período coberto pela base

| Ano  | Status     |
|------|------------|
| 2022 | ✅ Completo |
| 2023 | ✅ Completo |
| 2024 | ✅ Completo |
| 2025 | ✅ Completo |
| 2026 | ✅ Parcial  |

---

## 📋 Dependências

| Biblioteca | Versão mínima | Para que serve               |
|------------|---------------|------------------------------|
| pandas     | 1.3+          | Manipulação de dados         |
| openpyxl   | 3.0+          | Leitura e escrita de .xlsx   |

---

## 👨‍💻 Autor

Projeto desenvolvido para capacitação interna da equipe do Zé Pequeno.
