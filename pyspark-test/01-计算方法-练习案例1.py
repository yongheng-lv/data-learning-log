"""
计算并统计文本中每个单词出现的次数
"""
from pyspark import SparkContext, SparkConf
conf = SparkConf().setMaster("local[*]").setAppName("text_spark")
sc = SparkContext(conf=conf)
# 读取数据文件  ->textFile算子
rdd = sc.textFile("hello.txt")
# 取出全部单词  ->flatMap算子
word = rdd.flatMap(lambda x: x.split(" "))
# 将所有单词换成二元元组    ->map算子
word_one = word.map(lambda word: (word, 1))
# 分组求和  ->reduceBy算子
result = word_one.reduceByKey(lambda a, b: a + b)
# 对结果进行降序    ->排序算子sortBy
final = result.sortBy(lambda x: x[1], ascending = False, numPartitions = 1)
print(final.collect())
sc.stop()