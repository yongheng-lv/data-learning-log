import json
from pyspark import SparkContext, SparkConf
conf = SparkConf().setMaster("local[*]").setAppName("text_spark")
conf.set("spark.default.parallelism", "1")
sc = SparkContext(conf=conf)
# 将文件转换为rdd
file_rdd = sc.textFile("search_log.txt")
# 需求一 热门搜索时间Top3
time_top3 = file_rdd.map(lambda x: x.split("\t")).\
            map(lambda x: x[0][:2]).\
            map(lambda x: (x, 1)).\
            reduceByKey(lambda a, b: a + b).\
            sortBy(lambda x: x[1], ascending = False, numPartitions = 1).\
            take(3)
print("热门搜索时间top3为:",time_top3)
# 需求二 热门搜索词top3
words_top3 = file_rdd.\
    map(lambda x: x.split("\t")).\
        map(lambda x: x[2]).\
            map(lambda x: (x, 1)).\
                reduceByKey(lambda a, b: a + b).\
                    sortBy(lambda x: x[1], ascending = False, numPartitions = 1).\
                        take(3)
print("热门搜索词top3为:",words_top3)
# 需求三 统计 黑马程序员 这个关键词在哪个时段被搜索的最多
time_heima = file_rdd.map(lambda x: x.split("\t")).\
filter(lambda x: x[2] == '黑马程序员').\
map(lambda x: (x[0][:2], 1)).\
reduceByKey(lambda a, b: a + b).\
sortBy(lambda x: x[1], ascending = False, numPartitions = 1).\
take(1)
print(time_heima)
# 需求四 转换为json文件，写出到文件中
file_rdd.map(lambda x: x.split("\t")).\
map(lambda x: {"time": "x[0]", "user_id": "x[1]", "key_word": "x[2]", "rank1": "x[3]", "rank4": "x[4]", "url": x[5]}).\
saveAsTextFile("output_json")