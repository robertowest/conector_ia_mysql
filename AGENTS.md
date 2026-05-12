# MySQL Database Connector

## Quick Start

1. Edit `config.json` with your database credentials
2. Install: `pip install mysql-connector-python`
3. Run: `python ejemplo.py`

## Estructura del Proyecto

- `config.json` - Configuración de conexión (host, usuario, contraseña, base de datos)
- `db_config.py` - Carga y validación de configuración
- `db_connector.py` - Conector principal con métodos de consulta y esquema
- `ejemplo.py` - Ejemplo de uso

## Uso del Conector

```python
from db_connector import DatabaseConnector

with DatabaseConnector() as db:
    db.execute_query("SELECT * FROM tabla")
    resultados = db.fetch_all()
```

## Métodos Disponibles

| Método | Descripción |
|--------|-------------|
| `execute_query(query, params)` | Ejecutar consulta SQL |
| `fetch_one()` | Obtener un registro |
| `fetch_all()` | Obtener todos los registros |
| `get_all_tables()` | Lista de tablas en la DB |
| `get_table_schema(table)` | Esquema de una tabla |
| `get_table_foreign_keys(table)` | FK de una tabla |
| `get_database_schema()` | Esquema completo de todas las tablas |

## Configuración

Editar `config.json`:
```json
{
  "database": {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "tu_password",
    "database": "midb"
  }
}
```