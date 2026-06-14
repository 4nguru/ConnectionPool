# create connection pool
# db_pool.py
from contextlib import contextmanager
import queue
import psycopg2


class SimpleConnectionPool:
    def __init__(self, dsn, pool_size):
        # created queue of size of connection pool
        self.pool_size = pool_size
        self.pool = queue.Queue(maxsize=pool_size)

        #initialize connections to the postgresql
        for _ in range(pool_size):
            try:
                conn = psycopg2.connect(dsn)
                self.pool.put(conn)
            except psycopg2.OperationalError as e:
                print(f"Failed to connect to DB during initialisation {e}")
                raise

    @contextmanager
    def get_connection(self, time_out=2.0):
        conn = None
        try:
            conn = self.pool.get(timeout=time_out)
            yield conn
        except queue.Empty:
            raise TimeoutError("Error: Connection timeout, no database connection available")
        finally:
            if conn is not None:
                self.pool.put(conn)
