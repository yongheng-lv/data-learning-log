from pyspark import SparkConf, SparkContext
import os
os.environ['PYSPARK_PYTHON'] = "/Users/wulixiwa/.workbuddy/binaries/python/versions/3.13.12/bin/python3"
conf = SparkConf().setMaster("local[8]").setAppName("text_spark")
sc = SparkContext(conf=conf)
rdd = sc.parallelize([1,2, 3, 4, 5])
# 通过map方法将数据都乘10
def func(data):
    return data * 10
rdd1 = rdd.map(func)
print(rdd1.collect())