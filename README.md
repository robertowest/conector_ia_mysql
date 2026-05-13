# dbconnect

CLI para consultar bases de datos MySQL usando lenguaje natural con Ollama (LLM local).

## Requisitos Previos

- Python 3.8+
- MySQL 8.0+
- Ollama instalado y ejecutándose

## Instalación

1. Clonar el repositorio:
```bash
cd dbconnect
```

2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

3. Configurar conexión en `config.json`:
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

4. Asegurar que Ollama esté ejecutándose:
```bash
ollama serve
```

## Estructura del Proyecto

| Archivo | Descripción |
|---------|-------------|
| `config.json` | Configuración de conexión a la base de datos |
| `db_config.py` | Carga y validación de configuración |
| `db_connector.py` | Conector principal con métodos de consulta |
| `ollama_client.py` | Cliente para interactuar con Ollama |
| `chat_sql.py` | Chat interactivo para preguntas en lenguaje natural |
| `ejemplo.py` | Ejemplo de uso del conector |
| `requirements.txt` | Dependencias Python |
| `dbase/midb.sql` | Schema de la base de datos de ejemplo |

## Uso

### Chat Interactivo

Ejecutar preguntas en lenguaje natural:
```bash
python chat_sql.py
```

Ejemplo de sesión:
```
Pregunta: ¿Cuántos clientes hay en la tabla?
SQL generado:
SELECT COUNT(*) AS total_clientes FROM cliente

Datos:
[{'total_clientes': 150}]

Respuesta:
Hay 150 clientes en la base de datos.
```

### Ejemplo Básico

```bash
python ejemplo.py
```

Muestra el esquema completo de la base de datos y ejemplos de datos.

## API del Conector

```python
from db_connector import DatabaseConnector

with DatabaseConnector() as db:
    db.execute_query("SELECT * FROM tabla")
    resultados = db.fetch_all()
```

### Métodos Disponibles

| Método | Descripción |
|--------|-------------|
| `execute_query(query, params)` | Ejecutar consulta SQL |
| `fetch_one()` | Obtener un registro |
| `fetch_all()` | Obtener todos los registros |
| `get_all_tables()` | Lista de tablas en la DB |
| `get_table_schema(table)` | Esquema de una tabla |
| `get_table_foreign_keys(table)` | Foreign keys de una tabla |
| `get_database_schema()` | Esquema completo de todas las tablas |

## Seguridad

- Solo se permiten consultas `SELECT`
- Se blocean: INSERT, UPDATE, DELETE, DROP, TRUNCATE, ALTER, CREATE
- El LLM solo genera SQL basado en el esquema real de la base de datos

## Configuración de Ollama

El proyecto usa el modelo `qwen2.5-coder:3b` por defecto. Para cambiar el modelo, editar `ollama_client.py`:

```python
MODEL = "otro-modelo:version"
```

## Troubleshooting

**Error de conexión a MySQL:**
- Verificar que MySQL esté ejecutándose
- Revisar credenciales en `config.json`

**Error de conexión a Ollama:**
- Ejecutar `ollama serve`
- Verificar que el modelo esté descargado: `ollama list`