from app.generator import generate_sql
from app.validator import validate_sql
from app.executor import execute_sql
from app.executor import get_schema_from_db
import readline
import os
import atexit

HISTORY_FILE = ".sql_assistant_history"

if os.path.exists(HISTORY_FILE):
    readline.read_history_file(HISTORY_FILE)

atexit.register(readline.write_history_file, HISTORY_FILE)
readline.set_history_length(1000)  

def select_db():
    dbs = [f for f in os.listdir("db") if f.endswith(".db")]
    if not dbs:
        raise RuntimeError("No databases found in 'db/' folder.")

    print("Available databases:")
    for i, db_file in enumerate(dbs, 1):
        print(f"{i}. {db_file}")

    choice = input("Select DB by number: ").strip()
    try:
        choice = int(choice)
        db_path = os.path.join("db", dbs[choice - 1])
        return db_path
    except (ValueError, IndexError):
        print("Invalid choice, defaulting to first DB.")
        return os.path.join("db", dbs[0])


db_path = select_db()
SCHEMA = get_schema_from_db(db_path)

def main():
    print(f"SQL Assistant - using database: {os.path.basename(db_path)}")
    print("Type your question. Ctrl+C to exit.\n")

    while True:
        try:
            question = input("> ").strip()
            if not question:
                continue

            sql = generate_sql(SCHEMA, question)
            print("\nGenerated SQL:")
            print(sql)

            validate_sql(sql, db_path)

            columns, rows = execute_sql(sql, db_path)

            if not rows:
                print("\nNo results.\n")
                continue
 
            print()
            print(" | ".join(columns))
            print("-" * (len(columns) * 10))

            for row in rows:
                print(" | ".join(str(x) for x in row))
            print()

        except KeyboardInterrupt:
            print("\nBye.")
            break
        except Exception as e:
            print(f"\nError: {e}\n")


if __name__ == "__main__":
    main()
