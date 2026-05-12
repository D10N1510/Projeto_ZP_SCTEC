# Miniprojeto de Limpeza e Padronização de Dados de Venda  
## Empresa: Zé Pequeno – Paçocas e Rolhas

---

## 1. Contexto da Demanda


O **Time de Vendas** enviou uma nova atualização da base de dados de vendas (tabela_vendas_zp_mai26). 

- No caminho: **dados/nao_processados/tabela_vendas_zp_mai26**
  
Essa nova versão **ainda não está pronta para análises**, pois contém:

- Dados possivelmente duplicados, inconsistentes ou faltantes;
- Formatações diferentes para datas, valores monetários, nomes de clientes/produtos;
- Possíveis erros de digitação ou categorias incoerentes (ex.: “Pacoca”, “Paçoca”, “pacoca”).

## Dicionário de Campos — Base de Vendas

| Campo                 | Descrição                                                                                             |
|-----------------------|-------------------------------------------------------------------------------------------------------|
| `id_venda`            | Identificador único da venda (str).                                                                   |
| `data_venda`          | Data em que a venda foi registrada. Formato principal: `YYYY-MM-DD` (`2023-05-17`).                   |
| `regiao`              | Região associada à venda.                                                                             |
| `canal`               | Canal de venda (E-commerce ou Loja Física).                                                           |
| `produto`             | Nome/categoria do produto vendido (Paçoca ou Rolha).                                                  |
| `valor_R$_cx`         | Preço unitário por caixa. Regra-base: paçoca = `35.50`, rolha = `27.89`.                              |
| `unidades_vendidas_cx`| Quantidade de caixas vendidas na transação (int).                                                     |


O objetivo do grupo é transformar essa base bruta em um **conjunto de dados limpo, padronizado e pronto para análise**, utilizando **Python**.

![Fluxo do Miniprojeto – Do dado bruto à decisão inteligente](assets/miniprojetodemanda.png)

---

## 2. Objetivo Principal do Grupo

O grupo deverá:

1. **Validar e analisar** a nova versão dos dados de vendas enviada pelo Time de Vendas.
2. Aplicar processos de:
   - **Data Cleaning** (limpeza de dados);
   - **Data Wrangling** (transformação e padronização de dados).
3. Desenvolver um **script em Python** (`.py`), com:
   - Código limpo e organizado;
   - Comentários claros explicando cada etapa relevante;
   - Aplicação das regras de negócio definidas pelo grupo.

> **Nome do script**: `limpeza_"NomeDoGrupo".py`  
> Exemplo: `limpeza_Grupo1.py`, `limpeza_DadosAlpha.py`.

![Fluxo do Miniprojeto – Do dado bruto à decisão inteligente](assets/miniprojeto_flow.png)

---

## 3. Entregáveis Obrigatórios

O grupo deverá criar, **dentro da pasta do seu grupo**, uma pasta chamada:

> `Miniprojeto Limpeza`

Dentro dessa pasta, obrigatoriamente devem constar:

1. O script Python de limpeza:
   - `limpeza_"NomeDoGrupo".py`

2. Este arquivo de documentação de regras de negócio:
   - `POP_REGRAS_GRUPOX.md`  
   (onde `GRUPOX` é o identificador do grupo, por exemplo: `POP_REGRAS_GRUPO1.md`).

3. (Opcional) Arquivos adicionais, se o grupo julgar necessário, por exemplo:
   - Dicionário de dados usado (`dicionario_dados.md`);
   - Análise exploratória inicial (`analise_exploratoria.ipynb`);
   - Especificação técnica (`especificacao_tecnica.md`).

**Importante:**  
Se forem incluídos arquivos extras, o grupo deve **justificar a necessidade** desses documentos dentro do próprio `POP_REGRAS_GRUPOX.md` ou em uma seção específica deste README, explicando como ajudam no entendimento ou na qualidade do projeto.

![Resumo das Entregas – Passo a passo do Miniprojeto](assets/miniprojetoentregas.png)


---

## 4. Prazo de Entrega

- **Data limite:** 14/05/2026  
- **Horário limite:** 22h00

Recomenda-se que o grupo não deixe a entrega para o último momento, para evitar problemas de versionamento, conflitos de merge ou dificuldades técnicas de última hora.

---

## 5. Regras de Negócio (Exemplo de Conteúdo para o POP_REGRAS_GRUPOX.md)

No arquivo `POP_REGRAS_GRUPOX.md`, o grupo deve documentar, de forma explícita, **todas as regras de negócio aplicadas** na limpeza e padronização dos dados, **justificando cada uma delas**.

Abaixo, um exemplo de estrutura e tipos de regras que devem constar (adaptar conforme a base real):

### 5.1. Identificação de Registros Duplicados

- **Regra:** Considerar como duplicado qualquer registro que tenha os mesmos valores para `id_venda`, `data_venda`, `id_cliente` e `id_produto`.
- **Ação:** Manter apenas o primeiro registro encontrado e descartar os demais.
- **Justificativa:** Evitar contagem dupla de vendas, mantendo a integridade dos indicadores de faturamento e volume.

### 5.2. Tratamento de Valores Nulos

- **Regra:**  
  - Se `valor_venda` for nulo, o registro será marcado para análise manual ou removido (definir uma política clara).  
  - Se `desconto` for nulo, assumir desconto igual a `0`.
- **Ação:**  
  - Criar uma coluna `flag_inconsistencia` para marcar registros críticos.  
  - Preencher `desconto` nulo com `0`.
- **Justificativa:**  
  - `valor_venda` é essencial para análises financeiras; registros incompletos podem distorcer resultados.  
  - Desconto nulo em geral significa ausência de desconto, não erro de preenchimento.

### 5.3. Padronização de Datas

- **Regra:** Todas as datas devem ser convertidas para o formato ISO `YYYY-MM-DD`.
- **Ação:**  
  - Converter datas que venham em formatos como `DD/MM/YYYY`, `MM-DD-YYYY` etc.  
  - Criar uma validação para datas impossíveis (ex.: 31/02/2026).
- **Justificativa:** Facilitar ordenação, filtragem por período e integração com outros sistemas.

### 5.4. Padronização de Campos de Texto

- **Regra:**  
  - Nomes de clientes e produtos em **Title Case** (primeira letra maiúscula em cada palavra).  
  - Remover espaços extras no início e fim dos textos.  
  - Padronizar variações de produto (ex.: "Pacoca", "Paçoca", "paçoca") para um único valor oficial (ex.: "Paçoca").
- **Ação:**  
  - Aplicar normalização de texto e mapa de substituições (dicionário de equivalências).  
- **Justificativa:**  
  - Evitar duplicidade de categorias e simplificar agrupamentos por produto/cliente.

### 5.5. Validação de Valores Numéricos

- **Regra:**  
  - `quantidade` deve ser maior que 0.  
  - `valor_unitario` deve ser maior que 0.  
  - Se `valor_venda` ≠ `quantidade * valor_unitario` (considerando arredondamento), marcar como inconsistente.
- **Ação:**  
  - Corrigir registros óbvios (ex.: quantidade negativa por erro de digitação) ou marcar para tratamento manual.
- **Justificativa:**  
  - Garantir que os cálculos de receita sejam coerentes com a lógica de negócio.

### 5.6. Códigos e IDs

- **Regra:**  
  - IDs de cliente e produto devem ter um formato consistente (ex.: prefixo + número, tamanho fixo, sem espaços).
- **Ação:**  
  - Remover espaços, caracteres inválidos e padronizar o formato (ex.: `CLT0001`, `PRD-0010`).
- **Justificativa:**  
  - Facilitar a integração com outros sistemas internos e evitar chaves duplicadas.

### 5.7. Criação de Colunas Derivadas (se aplicável)

- **Regra:** Criar colunas derivadas que sejam úteis para análise, por exemplo:
  - `ano_venda`, `mes_venda`;
  - `categoria_produto` (a partir do produto).
- **Justificativa:**  
  - Agilizar análises e dashboards futuros, evitando retrabalho.

> Todas essas regras devem ser descritas e justificadas em detalhes no `POP_REGRAS_GRUPOX.md`, incluindo exemplos quando possível.

---

## 6. Estrutura Recomendada do Script `limpeza_"NomeDoGrupo".py`

O script deve ser **limpo, organizado e bem documentado**, seguindo uma estrutura semelhante a:

1. **Importação de bibliotecas**
   - Ex.: `pandas`, `numpy`, etc.

2. **Carregamento dos dados brutos**
   - Ler arquivos `.csv`, `.xlsx` ou outro formato definido.

3. **Análise exploratória inicial (opcional, mas recomendada)**
   - Ex.: `df.info()`, `df.describe()`, contagem de valores nulos.

4. **Aplicação das regras de limpeza e padronização**
   - Remoção/tratamento de nulos;
   - Remoção de duplicados;
   - Padronização de datas, textos e formatos;
   - Validação de consistência numérica;
   - Criação de colunas derivadas.

5. **Validações finais**
   - Conferir se as principais regras foram aplicadas corretamente.

6. **Exportação da base limpa**
   - Gerar o arquivo final, por exemplo: `vendas_limpo.csv`.

Cada etapa deve conter **comentários** explicando o que está sendo feito e, se necessário, referência à regra de negócio descrita no `POP_REGRAS_GRUPOX.md`.

---

## 7. Boas Práticas e Regras de Boa Conduta em Projetos Colaborativos no GitHub

Para garantir uma colaboração saudável, organizada e produtiva no GitHub, recomenda-se:

### 7.1. Organização de Branches

- Utilizar uma **branch principal** (por exemplo, `main` ou `master`) sempre estável.
- Criar **branches de feature** para cada tarefa específica:
  - Ex.: `feature/limpeza-datas`, `feature/tratamento-nulos`.
- Realizar **pull requests** (PRs) para juntar as alterações na branch principal, sempre que possível com revisão de pelo menos um colega.

### 7.2. Mensagens de Commit Claras

- Escrever mensagens de commit objetivas e descritivas:
  - Bom exemplo: `Adiciona tratamento de valores nulos em valor_venda`.
  - Evitar: `update`, `mudanças`, `ajustes`.
- Dividir grandes mudanças em commits menores e lógicos.

### 7.3. Padrão de Código e Estilo

- Seguir um padrão de estilo (ex.: PEP8 para Python).
- Utilizar nomes de variáveis claros e significativos.
- Comentar apenas o necessário: explicar o **porquê** de decisões complexas, não o óbvio.

### 7.4. Respeito e Comunicação

- Tratar todos os membros com respeito, tanto em comentários de código quanto em issues.
- Evitar linguagem agressiva ou irônica.
- Usar o GitHub (issues, PRs, comentários) para registrar dúvidas e decisões, mantendo histórico transparente.

### 7.5. Documentação e Transparência

- Manter este README e o `POP_REGRAS_GRUPOX.md` atualizados sempre que:
  - Novas regras de negócio forem definidas;
  - Mudanças significativas forem feitas no script.
- Documentar decisões importantes em issues ou notas, para que qualquer pessoa do grupo entenda o histórico.

### 7.6. Resolução de Conflitos de Código

- Antes de dar `push`, usar `git pull` para trazer alterações recentes.
- Resolver conflitos localmente com calma, conferindo se nenhuma linha importante foi perdida.
- Em caso de dúvida, pedir ajuda a um colega do grupo.

### 7.7. Boas Práticas de Arquivos

- Não versionar arquivos gerados automaticamente ou muito pesados, a menos que seja essencial.
- Utilizar `.gitignore` para excluir arquivos temporários ou específicos do ambiente (ex.: `.ipynb_checkpoints`, arquivos de log).

---

## 8. Resumo

- O grupo deve **limpar e padronizar** a nova base de dados de vendas da Zé Pequeno – Paçocas e Rolhas.
- A entrega exige:
  - Script Python `limpeza_"NomeDoGrupo".py`;
  - Arquivo `POP_REGRAS_GRUPOX.md` com todas as regras de negócio e justificativas;
  - Organização em uma pasta `Miniprojeto Limpeza`.
- A data limite é **14/05/2026 às 22h**.
- O projeto deve seguir **boas práticas de código e colaboração em GitHub**, conforme descrito acima.

Se quiser, posso na próxima mensagem sugerir um modelo inicial de `POP_REGRAS_GRUPOX.md` ou um esqueleto comentado do script `limpeza_"NomeDoGrupo".py`. Qual dos dois você prefere que eu monte primeiro?
