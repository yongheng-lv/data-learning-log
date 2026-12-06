"""
python pymysql 库的基础操作
"""
from pymysql import Connection
conn = Connection(
    host = "localhost",
    port = 3306,
    user = "root",
    password = "Root2026.mysql"
)
# print(conn.get_server_info())
# 执行费查询性质的sql
cursor = conn.cursor()  # 获取到游标对象
# 选择数据库
conn.select_db("learn_sql")
# 执行SQL
# cursor.execute("create table test_pymysql1(id int)")
cursor.execute("select * from student")
results = cursor.fetchall()  # 获取所有查询结果
for r in results:
    print(r)