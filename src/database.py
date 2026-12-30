
import sqlite3

from pathlib import Path
from contextlib import closing


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "smartdesk.db"


def get_connection():

    DB_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():

    with closing(get_connection()) as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descricao TEXT NOT NULL,
                categoria TEXT NOT NULL,
                prioridade TEXT NOT NULL,
                usuarios_afetados INTEGER,
                resumo TEXT NOT NULL,
                requer_atendimento_humano INTEGER NOT NULL,
                status TEXT NOT NULL DEFAULT 'Aberto',
                criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()


def create_ticket(
    descricao: str,
    categoria: str,
    prioridade: str,
    usuarios_afetados: int | None,
    resumo: str,
    requer_atendimento_humano: bool
) -> int:

    with closing(get_connection()) as connection:

        cursor = connection.execute("""
            INSERT INTO tickets (
                descricao,
                categoria,
                prioridade,
                usuarios_afetados,
                resumo,
                requer_atendimento_humano
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            descricao,
            categoria,
            prioridade,
            usuarios_afetados,
            resumo,
            int(requer_atendimento_humano)
        ))

        connection.commit()

        return cursor.lastrowid


def list_tickets() -> list[dict]:

    with closing(get_connection()) as connection:

        cursor = connection.execute("""
            SELECT * FROM tickets
            ORDER BY id DESC
        """)

        return [
            dict(row)
            for row in cursor.fetchall()
        ]


def get_ticket(ticket_id: int) -> dict | None:

    with closing(get_connection()) as connection:

        cursor = connection.execute("""
            SELECT * FROM tickets
            WHERE id = ?
        """, (ticket_id,))

        ticket = cursor.fetchone()

        return dict(ticket) if ticket else None


if __name__ == "__main__":

    initialize_database()

    print("Banco de dados inicializado com sucesso!")
    print(f"Localização: {DB_PATH}")
    print(f"Total de chamados: {len(list_tickets())}")
