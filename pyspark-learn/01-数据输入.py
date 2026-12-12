from pyspark import SparkConf, SparkContext
conf = SparkConf().setMaster("local[8]").setAppName("text_spark")
sc = SparkContext(conf=conf)
# 将python容器转化为rdd对象
rdd1 = sc.parallelize([1, 2, 3, 4, 5])
rdd2 = sc.parallelize((1, 2, 3, 4, 5))
rdd3 = sc.parallelize("abcdefg")
rdd4 = sc.parallelize({"key1": "value1", "key2": "value2"})
rdd5 = sc.parallelize({1, 2, 3, 4, 5})
print(rdd1.collect())
print(rdd2.collect())
print(rdd3.collect())
print(rdd4.collect())
print(rdd5.collect())

# 读取文件转rdd对象
rdd = sc.textFile("/Users/wulixiwa/Documents/txt1.txt")
print(rdd.collect())
sc.stop()