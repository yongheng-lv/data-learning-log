"""
需求，复制以上内容到文件中，使用Spark读取文件进行计算：
•各个城市销售额排名，从大到小
•全部城市，有哪些商品类别在售卖
•北京市有哪些商品类别在售卖
"""
import json
from pyspark import SparkContext, SparkConf
conf = SparkConf().setMaster("local[*]").setAppName("text_spark")
sc = SparkContext(conf=conf)
rdd = sc.textFile("orders.txt")
rdd1 = rdd.flatMap(lambda x: x.split("|"))
dict_rdd = rdd1.map(lambda x: json.loads(x))
# 二元转换
city_with_money_rdd = dict_rdd.map(lambda x: (x['areaName'], int(x['money'])))
# 聚组求和
city_money = city_with_money_rdd.reduceByKey(lambda a, b: a + b)
# 降序排列
money_sort = city_money.sortBy(lambda x: x[1], ascending = False, numPartitions = 1)
print("第一个结果是：",money_sort.collect())
# 需求2
category_rdd = dict_rdd.map(lambda x: x['category']).distinct()
print("需求二的结果：",category_rdd.collect())
# 需求三
beijing = dict_rdd.filter(lambda x: x['areaName'] == '北京')
beijing_category = beijing.map(lambda x: x['category']).distinct()
print("需求三的结果是：",beijing_category.collect())
sc.stop()
