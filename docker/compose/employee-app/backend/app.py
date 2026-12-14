import os
import time
import psycopg2
from flask import Flask, request, jsonify

app = Flask(__name__)


def get_db():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"]
    )


def init_db():
    retries = 10

    while retries > 0:
        try:
            conn = get_db()
            cur = conn.cursor()

            cur.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    department VARCHAR(100) NOT NULL,
                    email VARCHAR(100) NOT NULL
                )
            """)

            conn.commit()
            cur.close()
            conn.close()

            print("Database initialized.")
            return

        except psycopg2.OperationalError:
            retries -= 1
            print(f"DB not ready, retrying... ({retries} left)")
            time.sleep(3)

    print("Could not connect to database.")
    exit(1)


@app.route("/employees", methods=["GET"])
def get_employees():
    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        "SELECT id, name, department, email FROM employees ORDER BY id"
    )

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return jsonify([
        {
            "id": r[0],
            "name": r[1],
            "department": r[2],
            "email": r[3]
        }
        for r in rows
    ])


@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json()

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO employees (name, department, email) VALUES (%s, %s, %s)",
        (data["name"], data["department"], data["email"])
    )

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({"message": "Employee added"}), 201


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
