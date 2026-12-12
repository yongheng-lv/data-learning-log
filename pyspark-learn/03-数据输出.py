from pyspark import SparkConf, SparkContext
conf = SparkConf().setMaster("local[8]").setAppName("text_spark")
sc = SparkContext(conf=conf)
rdd = sc.parallelize([1, 2, 3, 4, 5])
rdd_list: list = rdd.collect()
print(rdd_list,type(rdd_list))
