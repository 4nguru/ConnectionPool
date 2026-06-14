# this is main file that spawns threads
import threading

from db_pool import SimpleConnectionPool  # Importing the class from File 1
from worker import db_worker

if __name__ == "__main__":
    # Data Source Name (DSN) for PostgreSQL
    DSN = "dbname=test user=postgres password=secret host=localhost port=5432"

    # Create DB pool
    db_pool = SimpleConnectionPool(DSN, pool_size=2)

    # Spin up 10 threads competing for 2 connection pools
    threads = []
    for i in range(10):
        t = threading.Thread(target=db_worker, args=(db_pool, i))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
