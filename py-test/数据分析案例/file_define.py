"""
和文件相关的类定义
"""
# 定义一个抽象类
from data_define import Record
import json

class FileReader:

    def read_data(self) -> list[Record]:
        pass

class TextFileReader(FileReader):
    
    def __init__(self, path):
        self.path = path
        # 复写
    def read_data(self) -> list[Record]:
        f = open(self.path, "r", encoding = "UTF-8")
        record_list:list[Record] = []
        for line in f.readlines():
            line = line.strip()    # 删除回车空格符
            data_list = line.split(",")
            record = Record(data_list[0], data_list[1], int(data_list[2]), data_list[3])
            record_list.append(record)
        f.close()
        return record_list
        
class JsonFileReader(FileReader):
    def __init__(self, path):
        self.path = path
        
    def read_data(self) -> list[Record]:
        f = open(self.path, "r", encoding = "UTF-8")

        record_list:list[Record] = []
        for line in f.readlines():
            data_dict = json.loads(line)
            record = Record(data_dict["date"], data_dict["order_id"], int(data_dict["money"]), data_dict["province"])
            record_list.append(record)
        
        f.close()
        return record_list
if __name__ == '__main__':
    text_file_reader = TextFileReader("/Users/wulixiwa/Documents/2011年1月销售数据.txt")
    json_file_reader = JsonFileReader("/Users/wulixiwa/Documents/2011年2月销售数据JSON.txt")
    list1 = text_file_reader.read_data()
    list2 = json_file_reader.read_data()
    for l in list1:
        print(l)
    for l in list2:
        print(l)