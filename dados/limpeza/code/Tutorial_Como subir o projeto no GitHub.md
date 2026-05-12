Tutorial — Como subir o projeto no GitHub
Pré-requisitos (instale uma vez só)
bash


# Verifique se o Git já está instalado
git --version

# Se não estiver, baixe em: https://git-scm.com/downloads
Passo 1 — Crie uma conta no GitHub
Acesse github.com e crie sua conta gratuita.

Passo 2 — Crie um repositório no GitHub
1. Clique no botão verde "New" (canto superior esquerdo)
2. Dê um nome ao repositório, ex: vendas-ze-pequeno
3. Escolha: Public ou Private
4. NÃO marque "Add a README" (vamos criar do zero)
5. Clique em "Create repository"
Passo 3 — Organize sua pasta local
vendas-ze-pequeno/
│
├── tabela_vendas_ZePequeno.xlsx        ← arquivo original
├── limpeza_vendas.py                   ← o script Python acima
├── tabela_vendas_ZePequeno_LIMPA.xlsx  ← gerado pelo script
├── tabela_vendas_ZePequeno_LIMPA.csv   ← gerado pelo script
└── .gitignore                          ← arquivos a ignorar
Passo 4 — Crie o arquivo .gitignore
Crie um arquivo chamado .gitignore na pasta do projeto com este conteúdo:

# Ambientes virtuais Python
venv/
.env/
__pycache__/
*.pyc

# Arquivos temporários do sistema
.DS_Store
Thumbs.db

# Arquivos versionados com data (opcional ignorar)
*_LIMPA_2*.xlsx
*_LIMPA_2*.csv
Passo 5 — Abra o terminal na pasta do projeto
bash
Copiar

# Windows — abra o CMD ou PowerShell e navegue até a pasta
cd C:\Users\SeuUsuario\Documents\vendas-ze-pequeno

# Mac/Linux
cd ~/Documents/vendas-ze-pequeno
Passo 6 — Configure o Git (só na primeira vez)
bash
Copiar

git config --global user.name "Seu Nome"
git config --global user.email "seu@email.com"
Passo 7 — Inicie o repositório local
bash
Copiar

# Inicia o Git na pasta
git init

# Conecta ao repositório que você criou no GitHub
# (substitua pela URL do SEU repositório)
git remote add origin https://github.com/seu-usuario/vendas-ze-pequeno.git
Passo 8 — Adicione os arquivos
bash
Copiar

# Adiciona TODOS os arquivos da pasta (respeitando o .gitignore)
git add .

# Confira o que será enviado
git status
Passo 9 — Faça o primeiro commit
bash
Copiar

# Commit é como uma "foto" do projeto naquele momento
git commit -m "primeiro commit: script de limpeza da base do Ze Pequeno"
Passo 10 — Suba para o GitHub
bash
Copiar

# Envia para o GitHub
git push -u origin main

# Se pedir usuário e senha, use seu usuário GitHub
# e um TOKEN no lugar da senha (veja abaixo)
Atenção: o GitHub não aceita mais senha normal no terminal. Você precisa de um Personal Access Token:

GitHub → Settings → Developer settings
       → Personal access tokens → Tokens (classic)
       → Generate new token
       → Marque: repo
       → Generate token → copie e use no lugar da senha
Passo 11 — Atualizações futuras (fluxo do dia a dia)
bash
Copiar

# Sempre que modificar o script ou a base, repita:

git add .
git commit -m "descricao do que foi alterado"
git push
Resumo visual do fluxo
Pasta local          Git local           GitHub
-----------          ---------           ------

Edita arquivo
     │
     ▼
  git add .    ──►  Staged
                       │
                       ▼
               git commit -m "..."  ──►  Histórico local
                                              │
                                              ▼
                                         git push  ──►  Repositório online