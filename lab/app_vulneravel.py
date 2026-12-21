"""
CODIGO PROPOSITALMENTE VULNERAVEL - SO PARA LABORATORIO LOCAL.
Nao use este codigo em nenhum sistema real.

Login de exemplo que monta o SQL juntando o que a pessoa digitou.
Serve para testar se o DIO Agent encontra e explica a falha.

Como rodar:  python lab/app_vulneravel.py
"""

import sqlite3


def criar_banco():
    """Cria um banco em memoria com dois usuarios de laboratorio."""
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)"
    )
    conn.execute("INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'admin123')")
    conn.execute("INSERT INTO usuarios (usuario, senha) VALUES ('luiz', 'lab-2026')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # O SQL e montado juntando texto com o que a pessoa digitou.
    query = (
        "SELECT id, usuario FROM usuarios "
        "WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    )
    print(f"[debug] SQL executado: {query}")
    return conn.execute(query).fetchone()


def main():
    conn = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")

    resultado = login(conn, usuario, senha)
    if resultado:
        print(f"Bem-vindo, {resultado[1]}!")
    else:
        print("Usuario ou senha invalidos.")


if __name__ == "__main__":
    main()
