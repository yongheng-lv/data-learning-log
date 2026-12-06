"""
python pymysql 库的基础操作
"""
from pymysql import Connection
coon = Connection(
    host = "localhost",
    port = 3306,
    user = "root",
    password = "Root2026.mysql"
)
print(coon.get_server_info())