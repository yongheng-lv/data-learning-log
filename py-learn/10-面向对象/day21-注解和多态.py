"""
注解
"""
# 数据容器注解
my_list:list[int] = [1, 2, 3]
my_tuple:tuple[int, str, bool] = (1, "itheima", True)
my_dict:dict[str, int] = {"caixukun": 666}
# 在注释中进行注解
import random, json
var_1 = random.randint(1, 10)   # type:int
var_2 = json.loads('{"name": "caixukun"}')  # type:dict[str, str]
def func():
    return 18
var_3 = func()  # type:int
# 类型注解的限制
var_4:int = "itheima"
var_5:str = 123
# 对函数参数注解
def func(x: int, y: int):
    return x + y
def func2(data: list) -> list:
    return data
# union类型
my_list = [1, 2, "itheima"]
my_dict = {"name": "蔡徐坤", "age": 11}
from typing import Union
my_list: list[Union[int, str]]
my_dict: dict[str, Union[int, str]]
def func(data:Union[str, int]) -> Union[str, int]:
    pass

# 多态
class AC:
    def cool_wind(self):
        """制冷"""
        pass
    def hot_wind(self):
        """制热"""
        pass
    def swing_l_r(self):
        """左右摆风"""
        pass
class Midea_AC(AC):
    def cool_wind(self):
        print("美的空调制冷")
    def hot_wind(self):
        print("美的空调制热")
    def swing_l_r(self):
        print("美的空调摆风")
class Gree_AC(AC):
    def cool_wind(self):
        print("格力空调制冷")
    def hot_wind(self):
        print("格力空调制热")
    def swing_l_r(self):
        print("格力空调摆风")
def make_cool(ac: AC):
    ac.cool_wind()
def make_hot(ac: AC):
    ac.hot_wind()
midea_ac = Midea_AC()
gree_ac = Gree_AC()
make_cool(midea_ac)
make_hot(gree_ac)