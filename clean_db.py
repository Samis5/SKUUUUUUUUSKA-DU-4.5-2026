import psycopg2

conn = psycopg2.connect(
    database="moj_velky_projekt",
    user="moj_velky_projekt_user",
    password="wELkRf1GyjvJjNqmr8QbvJCY0GtpoRBc",
    host="dpg-d7ng6ehkh4rs73b6a5i0-a.oregon-postgres.render.com",
    port="5432"
)

cur = conn.cursor()

cur.execute("""
INSERT INTO users (meno, vek)
VALUES ('Jano', 20), ('Peter', 25);
""")

conn.commit()
cur.close()
conn.close()

print("Dáta vložené")
