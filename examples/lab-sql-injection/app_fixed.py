"""
Laboratório de SQL Injection — versão CORRIGIDA, para estudo local.

A correção é a consulta parametrizada: o SQL fica fixo no código e os
valores digitados viajam separados, como dados. Assim, a entrada do
usuário nunca vira parte do comando.

Rode com: python3 app_fixed.py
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


def login_seguro(conexao: sqlite3.Connection, nome: str, senha: str) -> bool:
    # CORREÇÃO: marcadores "?" no SQL e valores passados à parte.
    # O banco trata nome e senha sempre como dados, nunca como comando.
    consulta = "SELECT id FROM usuarios WHERE nome = ? AND senha = ?"
    cursor = conexao.execute(consulta, (nome, senha))
    return cursor.fetchone() is not None


if __name__ == "__main__":
    banco = criar_banco()

    print("Login correto (admin):", login_seguro(banco, "admin", "senha-do-laboratorio"))
    print("Login com senha errada:", login_seguro(banco, "admin", "errada"))
    # A mesma entrada maliciosa do laboratório agora é só um nome de
    # usuário que não existe: a injeção foi mitigada.
    print(
        "Tentativa de SQL Injection no laboratório:",
        login_seguro(banco, "admin' --", "qualquer-coisa"),
    )
