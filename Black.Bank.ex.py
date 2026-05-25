# ==========================================
# EXEMPLO DE BANCO DE DADOS EM PYTHON
# ==========================================

# 1. IMPORTANDO A BIBLIOTECA SQLITE3
# ----------------------------------
# A biblioteca sqlite3 permite criar e manipular
# bancos de dados SQLite diretamente no Python.

import sqlite3


# 2. CRIANDO A CONEXÃO COM O BANCO
# --------------------------------
# O comando connect cria um arquivo de banco
# de dados chamado "loja.db".
# Se o arquivo não existir, ele será criado.

conexao = sqlite3.connect("black.bank")


# 3. CRIANDO UM CURSOR
# --------------------
# O cursor é responsável por executar os comandos SQL.

cursor = conexao.cursor()


# 4. CRIANDO UMA TABELA
# ---------------------
# CREATE TABLE cria uma tabela chamada "clientes".
# Os campos da tabela serão:
# id      -> número inteiro
# nome    -> texto
# email   -> texto

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL
)
""")


# 5. INSERINDO DADOS NA TABELA
# ----------------------------
# INSERT INTO adiciona informações dentro da tabela.

cursor.execute("""
INSERT INTO clientes (nome, email)
VALUES ('Maria', 'maria@email.com')
""")

cursor.execute("""
INSERT INTO clientes (nome, email)
VALUES ('João', 'joao@email.com')
""")


# 6. SALVANDO AS ALTERAÇÕES
# -------------------------
# commit() confirma as mudanças no banco de dados.

conexao.commit()


# 7. CONSULTANDO OS DADOS
# -----------------------
# SELECT busca as informações armazenadas.

cursor.execute("SELECT * FROM clientes")

# fetchall() pega todos os registros encontrados.
dados = cursor.fetchall()


# 8. MOSTRANDO OS DADOS
# ---------------------

print("Lista de clientes:")

for cliente in dados:
    print(cliente)


# 9. FECHANDO A CONEXÃO
# ---------------------
# close() encerra a conexão com o banco.

conexao.close()