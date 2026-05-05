import psycopg

conn = psycopg.connect(
    "postgresql://user:password123@localhost:5433/meubanco"
)

print("Conectou!")