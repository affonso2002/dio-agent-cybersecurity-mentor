"""Exemplo didático e intencionalmente vulnerável de SQL Injection.

Uso exclusivo em exercício local. O banco é SQLite em memória; nenhum serviço
é iniciado e nenhuma conexão de rede é realizada.
"""

import sqlite3


def create_demo_connection():
    """Cria uma base efêmera com dados fictícios para o exercício."""
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    connection.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("aluno", "senha-de-laboratorio"),
    )
    connection.commit()
    return connection


def authenticate(connection, username, password):
    """Retorna True se encontrar usuário e senha (implementação vulnerável)."""
    # VULNERÁVEL: concatena dados recebidos diretamente no comando SQL.
    query = (
        "SELECT id FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    return connection.execute(query).fetchone() is not None


if __name__ == "__main__":
    db = create_demo_connection()
    print("Demonstração local — banco SQLite em memória.")
    print("Não use este padrão em aplicações reais.")
    user = input("Usuário: ")
    secret = input("Senha: ")
    try:
        print("Login aceito" if authenticate(db, user, secret) else "Login recusado")
    except sqlite3.Error:
        print("Erro na consulta (detalhes omitidos no exemplo).")
    finally:
        db.close()
