"""
Versao corrigida do login de laboratorio.

O que mudou em relacao a app_vulneravel.py:
1. Consulta parametrizada (?): o que a pessoa digita vira dado, nunca parte
   do comando SQL. Mitiga o SQL Injection (CWE-89).
2. Senha guardada como hash PBKDF2 com salt, e nao em texto puro (CWE-256).
3. Comparacao do hash em tempo constante (hmac.compare_digest).
4. O SQL nao e mais impresso na tela, e a mensagem de erro e generica.
5. Limite de tentativas por execucao (CWE-307).

Como rodar:  python lab/app.py
"""

import hashlib
import hmac
import os
import sqlite3

ITERACOES = 600_000  # quanto mais iteracoes, mais caro fica um ataque de forca bruta
MAX_TENTATIVAS = 3

# Usuarios de exemplo SO para o laboratorio.
# Num sistema real, nenhum usuario ou senha fica escrito no codigo.
USUARIOS_LAB = [("admin", "admin123"), ("luiz", "lab-2026")]


def gerar_hash(senha, salt=None):
    """Transforma a senha em hash PBKDF2-SHA256 com salt aleatorio."""
    salt = salt or os.urandom(16)
    senha_hash = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERACOES)
    return salt, senha_hash


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE usuarios ("
        "id INTEGER PRIMARY KEY, "
        "usuario TEXT UNIQUE NOT NULL, "
        "salt BLOB NOT NULL, "
        "senha_hash BLOB NOT NULL)"
    )
    for usuario, senha in USUARIOS_LAB:
        salt, senha_hash = gerar_hash(senha)
        conn.execute(
            "INSERT INTO usuarios (usuario, salt, senha_hash) VALUES (?, ?, ?)",
            (usuario, salt, senha_hash),
        )
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # Consulta parametrizada: o banco recebe o comando e os dados separados.
    linha = conn.execute(
        "SELECT id, usuario, salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    ).fetchone()

    if linha is None:
        # Calcula um hash mesmo assim, para o tempo de resposta nao revelar
        # se o usuario existe ou nao.
        gerar_hash(senha)
        return None

    _, senha_hash = gerar_hash(senha, linha[2])
    if hmac.compare_digest(senha_hash, linha[3]):
        return linha[0], linha[1]
    return None


def main():
    conn = criar_banco()
    for _ in range(MAX_TENTATIVAS):
        usuario = input("Usuario: ")
        senha = input("Senha: ")
        resultado = login(conn, usuario, senha)
        if resultado:
            print(f"Bem-vindo, {resultado[1]}!")
            return
        print("Usuario ou senha invalidos.")
    print("Muitas tentativas. Tente novamente mais tarde.")


if __name__ == "__main__":
    main()
