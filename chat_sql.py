import re

from db_connector import DatabaseConnector
from ollama_client import ask_ollama


def build_schema_text(schema: dict) -> str:
    lines = []

    for table_name, table_info in schema.items():

        lines.append(f"Tabla {table_name}:")

        for column in table_info["columns"]:
            lines.append(
                f"- {column['COLUMN_NAME']} ({column['DATA_TYPE']})"
            )

        if table_info["foreign_keys"]:
            lines.append("Relaciones:")

            for fk in table_info["foreign_keys"]:
                lines.append(
                    f"- {fk['COLUMN_NAME']} -> "
                    f"{fk['REFERENCED_TABLE_NAME']}."
                    f"{fk['REFERENCED_COLUMN_NAME']}"
                )

        lines.append("")

    return "\n".join(lines)


def clean_sql(sql: str) -> str:
    sql = sql.strip()

    sql = re.sub(r"```sql", "", sql, flags=re.IGNORECASE)
    sql = re.sub(r"```", "", sql)

    return sql.strip()


def validate_sql(sql: str):
    sql_lower = sql.lower()

    if not sql_lower.startswith("select"):
        raise Exception("Solo SELECT permitido")

    blocked = [
        "insert",
        "update",
        "delete",
        "drop",
        "truncate",
        "alter",
        "create",
    ]

    for word in blocked:
        if re.search(rf"\b{word}\b", sql_lower):
            raise Exception(f"Operación bloqueada: {word}")


def main():
    with DatabaseConnector() as db:
        schema = db.get_database_schema()
        schema_text = build_schema_text(schema)

    while True:
        question = input("\nPregunta (o 'salir' para terminar): ")

        if question.lower() in ("salir", "quit", "exit", "q"):
            print("¡Hasta luego!")
            break

        if not question.strip():
            continue

        with DatabaseConnector() as db:
            prompt_sql = f"""
Eres un experto en MySQL.

Este es el esquema de la base de datos:

{schema_text}

Reglas:
- Usa solo SQL MySQL
- Usa únicamente SELECT
- No inventes tablas
- No inventes columnas
- Usa JOIN correctamente
- Devuelve únicamente SQL
- Sin explicaciones

Pregunta:
{question}
"""
            sql = ask_ollama(prompt_sql)
            sql = clean_sql(sql)

            print("\nSQL generado:")
            print(sql)

            validate_sql(sql)
            db.execute_query(sql)
            rows = db.fetch_all()

            print("\nDatos:")
            print(rows)

            prompt_response = f"""
Pregunta del usuario:
{question}

SQL ejecutado:
{sql}

Resultado:
{rows}

Responde en español de forma clara.
"""

            final_response = ask_ollama(prompt_response)

            print("\nRespuesta:")
            print(final_response)


if __name__ == "__main__":
    main()

