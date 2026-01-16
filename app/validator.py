from app.join_guard import validate_joins

FORBIDDEN_KEYWORDS = [
    "drop",
    "delete",
    "update",
    "insert",
    "alter",
    "create",
    "truncate"
]

def validate_sql(sql: str, db_path: str):
    lowered = sql.lower()

    if not lowered.startswith("select"):
        raise ValueError("Only SELECT queries are allowed")

    for kw in FORBIDDEN_KEYWORDS:
        if kw in lowered:
            raise ValueError(f"Forbidden keyword detected: {kw}")

    validate_joins(sql, db_path)
