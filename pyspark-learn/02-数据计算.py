from pyspark import SparkConf, SparkContext
conf = SparkConf().setMaster("local[8]").setAppName("text_spark")
sc = SparkContext(conf=conf)
rdd = sc.parallelize([1,2, 3, 4, 5])
# 通过map方法将数据都乘10
def func(data):
    return data * 10
rdd1 = rdd.map(func).map(lambda x: x + 5)   # 链式调用
# rdd1 = rdd.map(lambda x: x * 10)  # 匿名函数直接调用
# print(rdd1.collect())
rdd = sc.parallelize(["itheima 555", "111 666", "itcast itheima ithrima"])
rdd2 = rdd.flatMap(lambda x: x.split(" "))
print(rdd2.collect())