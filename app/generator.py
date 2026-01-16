from app.llm import call_llm

PROMPT_TEMPLATE = """You are an SQL assistant.
Given a database schema and a user question,
generate a valid SQLite SQL query.

Rules:
- Use ONLY SQLite syntax
- Return ONLY SQL
- Do NOT explain anything
- Do NOT use comments
- ONLY SELECT queries are allowed
- Follow these examples:
Schema:
users(id, name, email, age)
orders(id, user_id, product, price, created_at)

Example 1:
Question: Show all users older than 30
SQL: SELECT * FROM users WHERE age > 30;

Example 2:
Question: Show all orders with product "Laptop"
SQL: SELECT * FROM orders WHERE product = 'Laptop';

Example 3:
Question: Show all orders with user names
SQL: SELECT users.name, orders.product, orders.price
FROM users
JOIN orders ON users.id = orders.user_id;

Example 4:
Question: Count orders per user
SQL: SELECT users.name, COUNT(orders.id) as order_count
FROM users
JOIN orders ON users.id = orders.user_id
GROUP BY users.name;
Now generate SQL for this question:

Schema:
{schema}

Question:
{question}

SQL:
"""

def generate_sql(schema: str, question: str) -> str:
    prompt = PROMPT_TEMPLATE.format(
        schema=schema,
        question=question
    )

    sql = call_llm(prompt)

    sql = sql.strip()
    sql = sql.replace("```sql", "").replace("```", "").strip()

    if not sql.endswith(";"):
        sql += ";"

    return sql
