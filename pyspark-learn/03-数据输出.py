from pyspark import SparkConf, SparkContext
conf = SparkConf().setMaster("local[8]").setAppName("text_spark")
sc = SparkContext(conf=conf)

# ===== 第一段：输出为 python 对象 =====
rdd = sc.parallelize([1, 2, 3, 4, 5])

# collect算子 输出rdd为list对象
rdd_list: list = rdd.collect()
print(rdd_list, type(rdd_list))
# reduce算子 对rdd两两聚合
num = rdd.reduce(lambda a, b: a + b)
print(num)
# take算子 取出rdd前N个元素,组成list返回
take_rdd = rdd.take(3)
print(take_rdd)
# count算子 统计rdd中的数据个数
count_rdd = rdd.count()
print(count_rdd)

# ===== 第二段：输出到文件 =====
# 准备RDD1
rdd1 = sc.parallelize([1, 2, 3, 4, 5])
# 准备RDD2
rdd2 = sc.parallelize([("Hello", 3), ("Spark", 5), ("Hi", 7)])
# 准备RDD3
rdd3 = sc.parallelize([[1, 3, 5], [6, 7, 9], [11, 13, 11]])

# 输出到文件中（Mac 本地路径，目标目录不能预先存在）
rdd1.saveAsTextFile("/Users/wulixiwa/data-learning-log/pyspark-learn/output1")
rdd2.saveAsTextFile("/Users/wulixiwa/data-learning-log/pyspark-learn/output2")
rdd3.saveAsTextFile("/Users/wulixiwa/data-learning-log/pyspark-learn/output3")

# 全部干完，最后关一次
sc.stop()
