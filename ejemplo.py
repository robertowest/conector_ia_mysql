from db_connector import DatabaseConnector


def main():
    with DatabaseConnector() as db:
        db.execute_query("SELECT 1 AS test")
        result = db.fetch_one()
        print(f"Conexión test: {result}")

        db.execute_query("SHOW DATABASES")
        databases = db.fetch_all()
        print("\nBases de datos disponibles:")
        for db_name in databases:
            print(f"   - {db_name['Database']}")

        tables = db.get_all_tables()
        print(f"\nTablas en la base de datos ({len(tables)}):")
        for table in tables:
            print(f"   - {table}")

        print("\n" + "="*50)
        print("Esquema de la base de datos:")
        print("="*50)

        schema = db.get_database_schema()
        
        for table_name, table_info in schema.items():
            print(f"\n📋 Tabla: {table_name}")
            
            print("   Columnas:")
            for col in table_info["columns"]:
                nullable = "NULL" if col["IS_NULLABLE"] == "YES" else "NOT NULL"
                key = f" [{col['COLUMN_KEY']}]" if col["COLUMN_KEY"] else ""
                print(f"      - {col['COLUMN_NAME']}: {col['DATA_TYPE']} {nullable}{key}")
            
            if table_info["foreign_keys"]:
                print("   Foreign Keys:")
                for fk in table_info["foreign_keys"]:
                    print(f"      - {fk['COLUMN_NAME']} -> {fk['REFERENCED_TABLE_NAME']}.{fk['REFERENCED_COLUMN_NAME']}")

        print("\n" + "="*50)
        print("Consultas de ejemplo:")
        print("="*50)
        
        for table in tables[:3]:
            db.execute_query(f"SELECT * FROM {table} LIMIT 3")
            rows = db.fetch_all()
            print(f"\n📊 {table} (3 registros):")
            for row in rows:
                print(f"   {row}")


if __name__ == "__main__":
    main()