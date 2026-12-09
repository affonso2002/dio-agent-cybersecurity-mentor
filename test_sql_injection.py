"""Testes locais que demonstram a diferença entre concatenação e parâmetros."""

import unittest
from pathlib import Path
import sys

EXAMPLE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXAMPLE_DIR))

import app
import app_fixed


class SqlInjectionDemoTests(unittest.TestCase):
    def test_vulnerable_example_accepts_injected_condition(self):
        connection = app.create_demo_connection()
        try:
            # Entrada de demonstração que altera a lógica da consulta vulnerável.
            accepted = app.authenticate(connection, "aluno' OR '1'='1' -- ", "senha-errada")
            self.assertTrue(accepted)
        finally:
            connection.close()

    def test_fixed_example_rejects_injected_condition(self):
        connection = app_fixed.create_demo_connection()
        try:
            accepted = app_fixed.authenticate(
                connection, "aluno' OR '1'='1' -- ", "senha-errada"
            )
            self.assertFalse(accepted)
        finally:
            connection.close()

    def test_fixed_example_accepts_valid_credentials(self):
        connection = app_fixed.create_demo_connection()
        try:
            accepted = app_fixed.authenticate(
                connection, "aluno", "senha-de-laboratorio"
            )
            self.assertTrue(accepted)
        finally:
            connection.close()


if __name__ == "__main__":
    unittest.main()
