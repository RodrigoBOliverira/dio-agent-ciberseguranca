"""
Laboratório de SQL Injection — versão VULNERÁVEL, só para estudo local.

Este código existe para ser analisado e corrigido no desafio. Ele monta a
consulta SQL concatenando o que a pessoa digitou, que é exatamente a falha.
Nunca use este padrão em um sistema real e nunca teste contra sistemas
de terceiros.

Rode com: python3 app.py
"""

import sqlite3


def criar_banco() -> sqlite3.Connection:
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT, senha TEXT)"
    )
    # Usuários fictícios de laboratório. Em um sistema real, senhas seriam
    # guardadas com hash apropriado, nunca em texto puro.
    conexao.executemany(
        "INSERT INTO usuarios (nome, senha) VALUES (?, ?)",
        [("admin", "senha-do-laboratorio"), ("maria", "outra-senha-ficticia")],
    )
    return conexao


def login_vulneravel(conexao: sqlite3.Connection, nome: str, senha: str) -> bool:
    # FALHA: nome e senha entram direto no texto do SQL. A entrada do
    # usuário pode mudar o significado da consulta (SQL Injection).
    consulta = (
        f"SELECT id FROM usuarios WHERE nome = '{nome}' AND senha = '{senha}'"
    )
    cursor = conexao.execute(consulta)
    return cursor.fetchone() is not None


if __name__ == "__main__":
    banco = criar_banco()

    print("Login correto (admin):", login_vulneravel(banco, "admin", "senha-do-laboratorio"))
    print("Login com senha errada:", login_vulneravel(banco, "admin", "errada"))
    # Entrada maliciosa clássica de laboratório: fecha a aspa e adiciona
    # uma condição sempre verdadeira, comentando o resto da consulta.
    print(
        "Tentativa de SQL Injection no laboratório:",
        login_vulneravel(banco, "admin' --", "qualquer-coisa"),
    )
