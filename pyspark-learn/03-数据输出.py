from pyspark import SparkConf, SparkContext
conf = SparkConf().setMaster("local[8]").setAppName("text_spark")
sc = SparkContext(conf=conf)
rdd = sc.parallelize([1, 2, 3, 4, 5])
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
sc.stop()