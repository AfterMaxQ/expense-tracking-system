import mysql.connector
from contextlib import contextmanager
from logging_setup import setup_logger

logger = setup_logger('db_helper')

@contextmanager
def get_db_cursor(commit=False):
    logger.info("正在建立数据库连接")
    connection = mysql.connector.connect(
        host="127.0.0.1",
        password="123456",
        user="root",
        database="expense_manager"
    )
    logger.info("数据库连接建立成功")
    cursor = connection.cursor(dictionary=True)
    yield cursor
    if commit:
        logger.info("正在提交数据库事务")
        connection.commit()
        logger.info("数据库事务提交成功")
    cursor.close()
    connection.close()
    logger.info("数据库连接已关闭")

def fetch_expenses_for_date(expense_date):
    logger.info(f"开始查询日期为 {expense_date} 的支出记录")
    with get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM expenses WHERE expense_date = %s",(expense_date,))
        expenses = cursor.fetchall()
        logger.info(f"查询完成，找到 {len(expenses)} 条支出记录")
        return expenses

def delete_expenses_for_date(expense_date):
    logger.info(f"开始删除日期为 {expense_date} 的支出记录")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date = %s", (expense_date,))
        deleted_count = cursor.rowcount
        logger.info(f"删除操作完成，共删除 {deleted_count} 条记录")

def insert_expenses_fordate(expense_date, amount, category, notes):
    logger.info(f"开始插入支出记录: 日期={expense_date}, 金额={amount}, 类别={category}, 备注={notes}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("INSERT INTO expenses(expense_date, amount, category, notes) VALUES (%s,%s,%s,%s)",(expense_date, amount, category, notes))
        logger.info("支出记录插入成功")

def fetch_expense_summary(start_date, end_date):
    logger.info(f"开始查询支出汇总，日期范围: {start_date} 到 {end_date}")
    with get_db_cursor() as cursor:
        cursor.execute(
            '''SELECT category, SUM(amount) as total 
               FROM expenses WHERE expense_date
               BETWEEN %s and %s  
               GROUP BY category;''',
            (start_date, end_date)
        )
        data = cursor.fetchall()
        logger.info(f"支出汇总查询完成，共 {len(data)} 个类别的数据")
        return data

if __name__=="__main__":
    print(fetch_expense_summary("2024-08-01","2024-08-10"))