"""
python pymysql 库的基础操作
"""
from pymysql import Connection  # type: ignore[import-not-found]
conn = Connection(
    host = "localhost",             # 主机名
    port = 3306,                    # 端口号
    user = "root",                  # 用户名
    password = "Root2026.mysql",    # 密码
    # autocommit = True               # 自动提交
)
# print(conn.get_server_info())
# 执行费查询性质的sql
cursor = conn.cursor()  # 获取到游标对象
# 选择数据库
conn.select_db("learn_sql")
# 执行SQL
# cursor.execute("create table test_pymysql1(id int)")
cursor.execute("insert into student values(13,'吕永恒','男','2007-05-02','大数据','聊城')")
conn.commit()
cursor.execute("select * from student")
results = cursor.fetchall()  # 获取所有查询结果
for r in results:
    print(r)
conn.close() # 关闭连接
