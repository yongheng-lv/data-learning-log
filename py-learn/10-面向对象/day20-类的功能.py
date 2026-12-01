"""
魔术方法、封装、继承
"""
# 魔术方法
class Student:
    name = None
    age = None
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return f"这名练习生叫{self.name}，年龄是{self.age}"
    def __lt__(self, other):
        return self.age < other.age
    def __le__(self, other):
        return self.age <= other.age
    def __eq__(self, other):
        return self.age == other.age
stu1 = Student("蔡徐坤", 21)
stu2 = Student("周杰轮", 22)
print(str(stu1))
print(stu1 < stu2)
print(stu1 <= stu2)
print(stu2 >= stu1)
print(stu1 == stu2)

# 封装:公开的成员方法访问私有成员方法
class Phone:    # 定义一个类，内含私有成员变量和私有成员方法
    __current_votage = 0.2    # 私有成员变量 无法直接访问

    def __keep_single_core(self):   #定义一个私有成员方法
        print("CPU以单核模式运行")

    def call_by_5G(self): # 定义一个公开成员方法，调用私有成员变量和方法
        if self.__current_votage >= 1:
            print("5G通话已开启")
        else:
            self.__keep_single_core()
            print("电量不足，无法使用5G，以开启单核模式进行省电")
phone = Phone()
phone.call_by_5G()

# 继承

# 单继承
class Phone:
    IMEI = None
    producer = "HM"
    def call_by_4G(self):
        print("4G通话")
class Phone2026(Phone):
    face_id = "10010"
    def call_by_5G(self):
        print("5G通话")
phone = Phone2026()
print(phone.producer)
phone.call_by_5G()
phone.call_by_4G()

# 多继承
class NFCreder:
    nfc_type = "第五代"
    producer = "HM"
    def readcard(self):
        print("NFC读卡")
    def writecard(self):
        print("NFC写卡")
class RemoteControl:
    rc_type = "红外遥控"
    def control(self):
        print("红外遥控开启了")
class MyPhone(Phone, NFCreder, RemoteControl):  # 继承时，优先级从左到右递减
    pass    # 占位符确保代码可以运行
myphone = MyPhone()
print(myphone.producer) # Phone父类优先级高，优先调用phone里的producer成员变量

# 复写和使用父类成员
class Phone:
    IMEI = None
    producer = "itcast"
    def call_by_5g(self):
        print("使用5g进行通话")
class Myphone(Phone):
    producer = "itheima"    # 对父类成员变量复写
    def call_by_5g(self):   # 对父类成员方法复写
        print("使用CPU单核模式，确保通话时省电")
        # 调用父类成员方法和变量
        # 方式一
        print(f"父类成员变量是{Phone.producer}")
        Phone.call_by_5g(self)
        # 方式二
        print(f"父类的厂商是{super().producer}")
        super().call_by_5g()
phone = Myphone()
phone.call_by_5g()