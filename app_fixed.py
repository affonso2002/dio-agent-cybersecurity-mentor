"""Versão corrigida do exemplo: usa parâmetros SQL e SQLite em memória."""

import sqlite3


def create_demo_connection():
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
    """Mantém os valores separados da estrutura da consulta SQL."""
    query = "SELECT id FROM users WHERE username = ? AND password = ?"
    return connection.execute(query, (username, password)).fetchone() is not None


if __name__ == "__main__":
    db = create_demo_connection()
    print("Demonstração local — consulta parametrizada.")
    user = input("Usuário: ")
    secret = input("Senha: ")
    print("Login aceito" if authenticate(db, user, secret) else "Login recusado")
    db.close()
