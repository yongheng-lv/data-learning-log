from pyspark import SparkConf, SparkContext
conf = SparkConf().setMaster("local[8]").setAppName("text_spark")
sc = SparkContext(conf=conf)
rdd = sc.parallelize([1, 2, 3, 4, 5])
rdd_list: list = rdd.collect()  # collect算子 输出rdd为list对象
print(rdd_list,type(rdd_list))
num = rdd.reduce(lambda a, b: a + b)
print(num)