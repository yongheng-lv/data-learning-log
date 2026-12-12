from pyspark import SparkConf, SparkContext
conf = SparkConf().setMaster("local[8]").setAppName("text_spark")
sc = SparkContext(conf=conf)
rdd = sc.parallelize([1, 2, 3, 4, 5])

# 通过map方法将数据都乘10
def func(data):
    return data * 10
rdd1 = rdd.map(func).map(lambda x: x + 5)   # 链式调用
# rdd1 = rdd.map(lambda x: x * 10)  # 匿名函数直接调用
print(rdd1.collect())

# flatMap算子 具有解除嵌套功能的的map
rdd = sc.parallelize(["itheima 555", "111 666", "itcast itheima ithrima"])
rdd2 = rdd.flatMap(lambda x: x.split(" "))  # 解除嵌套+map功能
print(rdd2.collect())

# reduceByKey算子 聚合分组
rdd = sc.parallelize([('男',99),('女',99),('男',88),('女',66)])
rdd2 = rdd.reduceByKey(lambda a, b: a + b)
print(rdd2.collect())

# filter算子 过滤数据
rdd = sc.parallelize([1, 2, 3, 4, 5])
rdd3 = rdd.filter(lambda num: num % 2 == 0)
print(rdd3.collect())

# distinct算子 去重 无需传参
rdd = sc.parallelize([1 ,1, 2, 2, 3, 4, 4, 3, 5, 6, 7,  6])
rdd4 = rdd.distinct()
print(rdd4.collect())
sc.stop()