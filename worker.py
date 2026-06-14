# worker.py
import time
from db_pool import SimpleConnectionPool

def db_worker(pool, thread_id):
    thread_name = f"Thread-{thread_id}"
    try:
        with pool.get_connection(time_out=10.0) as conn:
            print(f"[{thread_name}] acquired connection. Writing to DB...")
            with conn.cursor() as cursor:
                # execute SQL connection
                cursor.execute("INSERT INTO thread_logs (thread_name) VALUES (%s);", (thread_name,))
                conn.commit()
                time.sleep(1)  # simulate DB execution

            print(f"[{thread_name}] finished successfully and inserted row.")

    except Exception as e:
        print(f"[{thread_name}] failed: {e}")