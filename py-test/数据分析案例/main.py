from file_define import FileReader, TextFileReader, JsonFileReader
from data_define import Record
from pyecharts.charts import Bar
from pyecharts.options import *
from pyecharts.globals import ThemeType
from pymysql import Connection
text_file_reader = TextFileReader("/Users/wulixiwa/Documents/2011年1月销售数据.txt")
json_file_reader = JsonFileReader("/Users/wulixiwa/Documents/2011年2月销售数据JSON.txt")
jan_data: list[Record] = text_file_reader.read_data()
feb_data: list[Record] = json_file_reader.read_data()
# 合并两个月份数据
all_data: list[Record] = jan_data + feb_data
"""
data_dict = {}
for record in all_data:
    if record.data in data_dict.keys():
        data_dict[record.data] += record.money
    else:
        data_dict[record.data] = record.money
print(data_dict)
bar = Bar(init_opts = InitOpts(theme = ThemeType.LIGHT))
bar.add_xaxis(list(data_dict.keys()))
bar.add_yaxis("销售额", list(data_dict.values()), label_opts=LabelOpts(
    is_show = False

))
bar.set_global_opts(
    title_opts= TitleOpts(title = "每日销售额")
)
bar.render("/Users/wulixiwa/py-learning-log/py-test/数据分析案例/每日销售额柱状图.html")
"""
conn = Connection(
    host = "localhost",
    port = 3306,
    user = "root",
    password = "Root2026.mysql",
    autocommit = True
)
cursor = conn.cursor()
conn.select_db("py_sql")
for record in all_data:
    sql = f"insert into orders(order_date,order_id,money,province)"\
    f"values('{record.date}','{record.order_id}','{record.money}','{record.province}')"
    cursor.execute(sql)
conn.close()