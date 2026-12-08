
import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}


def get_connection(database=None):
    return psycopg.connect(
        **DB_CONFIG,
        dbname=database or os.getenv("DB_NAME")
    )


def create_database():
    connection = psycopg.connect(
        **DB_CONFIG,
        dbname="postgres",
        autocommit=True
    )

    with connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT 1 FROM pg_database WHERE datname = 'qubitac'"
            )

            if cursor.fetchone() is None:
                cursor.execute("CREATE DATABASE qubitac")


def init_database():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS flows (
                    id BIGSERIAL PRIMARY KEY,
                    src_ip INET NOT NULL,
                    dst_ip INET NOT NULL,
                    src_port INTEGER,
                    dst_port INTEGER,
                    protocol VARCHAR(10) NOT NULL,
                    packets_count BIGINT DEFAULT 0,
                    bytes_count BIGINT DEFAULT 0,
                    start_time TIMESTAMP,
                    end_time TIMESTAMP
                )
                """
            )


def save_flow(src_ip, dst_ip, src_port, dst_port, protocol,
              packets_count, bytes_count, start_time, end_time):

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO flows
                (src_ip, dst_ip, src_port, dst_port, protocol,
                 packets_count, bytes_count, start_time, end_time)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (src_ip, dst_ip, src_port, dst_port, protocol,
                 packets_count, bytes_count, start_time, end_time)
            )


def get_flows(limit=100):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT *
                FROM flows
                ORDER BY id DESC
                LIMIT %s
                """,
                (limit,)
            )

            return cursor.fetchall()


def get_flow(flow_id):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM flows WHERE id = %s",
                (flow_id,)
            )

            return cursor.fetchone()
