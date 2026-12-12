"""
计算并统计文本中每个单词出现的次数
"""
from pyspark import SparkContext, SparkConf
conf = SparkConf().setMaster("local[*]").setAppName("text_spark")
sc = SparkContext(xonf=conf)
# 读取数据文件
rdd = sc.textFile("hello.txt")
# 取出全部单词

# 将所有单词换成二元元组
# 分组求和