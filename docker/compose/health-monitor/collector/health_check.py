import os
import time
import psutil
import psycopg2
from datetime import datetime


def get_db_connection():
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
            conn = get_db_connection()
            cur = conn.cursor()

            cur.execute("""
                CREATE TABLE IF NOT EXISTS health_metrics (
                    id SERIAL PRIMARY KEY,
                    timestamp TIMESTAMP NOT NULL,
                    cpu_percent FLOAT,
                    memory_percent FLOAT,
                    disk_percent FLOAT,
                    uptime_seconds FLOAT
                )
            """)

            conn.commit()
            cur.close()
            conn.close()

            print("Database initialized.", flush=True)
            return

        except psycopg2.OperationalError:
            retries -= 1
            print(f"Database not ready. Retries left: {retries}", flush=True)
            time.sleep(5)

    raise Exception("Could not connect to database.")


def collect_metrics():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent
    uptime = time.time() - psutil.boot_time()

    return cpu, memory, disk, uptime


def save_metrics(cpu, memory, disk, uptime):
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO health_metrics
        (timestamp, cpu_percent, memory_percent, disk_percent, uptime_seconds)
        VALUES (%s, %s, %s, %s, %s)
    """, (datetime.now(), cpu, memory, disk, uptime))

    conn.commit()
    cur.close()
    conn.close()


def main():
    init_db()

    print("Health collector started.", flush=True)

    while True:
        try:
            cpu, memory, disk, uptime = collect_metrics()

            save_metrics(cpu, memory, disk, uptime)

            print(
                f"Time: {datetime.now()} | "
                f"CPU: {cpu}% | Memory: {memory}% | "
                f"Disk: {disk}% | Uptime: {uptime:.0f}s",
                flush=True
            )

        except Exception as error:
            print(f"Error collecting metrics: {error}", flush=True)

        time.sleep(30)


if __name__ == "__main__":
    main()
