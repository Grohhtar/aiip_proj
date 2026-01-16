import re
import sqlite3

JOIN_REGEX = re.compile(
    r"join\s+(\w+)\s+on\s+(\w+)\.(\w+)\s*=\s*(\w+)\.(\w+)",
    re.IGNORECASE
)

FROM_REGEX = re.compile(
    r"from\s+(\w+)",
    re.IGNORECASE
)

def get_allowed_joins(db_path: str):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [row[0] for row in cursor.fetchall()]

    allowed = {}

    for table in tables:
        cursor.execute(f"PRAGMA foreign_key_list({table});")
        for fk in cursor.fetchall():
        
            ref_table = fk[2]
            from_col = fk[3]
            to_col = fk[4]
            allowed[(table, ref_table)] = (from_col, to_col)
            allowed[(ref_table, table)] = (to_col, from_col)  
    conn.close()
    return allowed


def validate_joins(sql: str, db_path: str):
    sql_lower = sql.lower()

    from_match = FROM_REGEX.search(sql_lower)
    if not from_match:
        return 

    base_table = from_match.group(1)

    joins = JOIN_REGEX.findall(sql_lower)
    allowed_joins = get_allowed_joins(db_path)

    for join_table, left_table, left_field, right_table, right_field in joins:
        tables = (left_table, join_table)

        if tables not in allowed_joins:
            raise ValueError(
                f"Invalid JOIN between tables '{left_table}' and '{join_table}'"
            )

        allowed_left, allowed_right = allowed_joins[tables]

        if not (left_field == allowed_left and right_field == allowed_right):
            raise ValueError(
                f"Invalid JOIN condition: {left_table}.{left_field} = "
                f"{right_table}.{right_field}. "
                f"Allowed: {left_table}.{allowed_left} = {join_table}.{allowed_right}"
            )
