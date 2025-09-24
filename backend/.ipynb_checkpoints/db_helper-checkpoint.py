import mysql.connector
from prometheus_client.decorator import contextmanager


@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password = 123456,
        database="expense_manager"
    )

