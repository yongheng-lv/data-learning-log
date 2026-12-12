from pyspark import SparkConf, SparkContext
conf = SparkConf().setMaster("local[8]").setAppName("text_spark")
# 方式一：SparkConf对象设置属性全局并行度为1
# conf.set("spark.default.parallelism","1")
sc = SparkContext(conf=conf)
    # 输出为python对象
# 方式二：在sc.parallelize([], 1) 设置属性全局并行度为1 针对单个rdd
rdd = sc.parallelize([1, 2, 3, 4, 5], 1)
# collect算子 输出rdd为list对象
rdd_list: list = rdd.collect()  
print(rdd_list,type(rdd_list))
# reduce算子 对rdd两两聚合
num = rdd.reduce(lambda a, b: a + b)
print(num)
# take算子 取出rdd前N个元素,组成list返回
take_rdd = rdd.take(3)
print(take_rdd)
# count算子 统计rdd中的数据个数
count_rdd = rdd.count()
print(count_rdd)

    # 输出到文件中
# 准备RDD1
rdd1 = sc.parallelize([1, 2, 3, 4, 5])

# 准备RDD2
rdd2 = sc.parallelize([("Hello", 3), ("Spark", 5), ("Hi", 7)])

# 准备RDD3
rdd3 = sc.parallelize([[1, 3, 5], [6, 7, 9], [11, 13, 11]])

# 输出到文件中
rdd1.saveAsTextFile("output1")
rdd2.saveAsTextFile("output2")
rdd3.saveAsTextFile("output3")
sc.stop()