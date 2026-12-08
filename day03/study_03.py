# def fab(n):
#     if n == 1:
#         return 1
#     else:
#         return n * fab(n-1)
#
# fab(3)
# print(fab(3))
# 这里有个坑，不定长位置参数会封装在一个元组中，如果传入的是字典，那么就是一个元组，for循环也执行一次
# import package.calculate
from package import calculate
# def cal_order_cost(*args, coupon=0, score=0, express=0.0):
#     """
#     计算总金额
#     :param args: 商品信息{"goodsName":{"price":999, num:2}}
#     :param coupon: 优惠券
#     :param score: 积分
#     :param express: 运费
#     :return: 总金额
#     """
#     total_price = 0
#     for item in args:
#         print(item)
#         # print(item["num"])
#         # print(item["price"])
#         total_price += item["num"] * item["price"]
#     if total_price >= 5000 and coupon <= total_price:
#         total_price -= coupon
#     if total_price >= 5000 and score // 100 <= total_price:
#         total_price -= score // 100
#     total_price += express
#     return total_price
#
#
# shopping_cart = {"18promax": {"price": 999, "num": 2}, "mac_pro": {"price": 10000, "num": 1}}
# sum_price = cal_order_cost(*shopping_cart.values(), coupon=100, score=1000, express=9.9)
# print(sum_price)

# 类型注解
# 函数的类型注解
# 模块操作
# print(calculate.circle_area(2))
#
# print(__name__)
#  class Animal:
#     pass

# class Animal:
#     pass
#
# cat = Animal()
# cat.color = "red"
# cat.name = "加菲猫"
# cat.age = 12
#
# print(cat)
# print(cat.name)
# print(cat.__dict__)
#
#
# if __name__ == "__main__":
#     calculate.circle_area(2)

# self 就是当前创建的实例
# class Animal:
#     def __init__(self, name:str, age:int):
#         self.name = name
#         self.age = age
#
# class Car:
#     def __init__(self, name:str, brand:str, price:float | int ):
#         self.name = name
#         self.brand = brand
#         self.price = price
#     def charging(self):
#         print(f"{self.name} is charging")
#     def total_price(self, discount:float | int, rate:float | int):
#         print(f"{self.name} is total_price {self.price - (self.price - discount) * self.price}")
#
# cat = Animal("cat", 1)
# benzi = Car("s600", "benzi", 9999999)
# print(cat.name)
# print(benzi.brand)

class Student:
    students = {}
    def __init__(self, name:str, math:float | int, english: float | int, chinese: float | int):
        self.name = name
        self.math = math
        self.english = english
        self.chinese = chinese
    def update_score(self, math:float | int = 0, english: float | int = 0, chinese: float | int = 0):
        if math is not None and math != 0:
            self.math = math
        if english is not None and english != 0:
            self.english = english
        if chinese is not None and chinese != 0:
            self.chinese = chinese
    def __str__(self):
        return f"姓名：{self.name} | 数学：{self.math} | 英语：{self.english} | 语文：{self.chinese} ｜ 总分：{self.chinese + self.english + self.math}"
class EduManagement:
    system_version = "1.0.0"
    system_name = "教务管理系统"
    def __init__(self):
        self.students = {}
    def add_student(self):
        name = input("请输入学生姓名：")
        math = float(input("请输入数学成绩："))
        english = float(input("请输入英语成绩："))
        chinese = float(input("请输入语文成绩："))
        if name not in self.students:
            self.students[name] = {"math": math, "english": english, "chinese": chinese}
            print("添加成功")
            print(self.students)
        else:
            print("学生已经存在")
    def update_student(self):
        name = input("请输入学生姓名：")
        if name not in self.students:
            print("请先添加学生")
        else:
            # print("1212112")
            math = float(input("请输入数学成绩："))
            english = float(input("请输入英语成绩："))
            chinese = float(input("请输入语文成绩："))
            self.students[name]["math"] = math
            self.students[name]["english"] = english
            self.students[name]["chinese"] = chinese
        print(self.students)
    def run(self):
        print(f"欢迎使用教务系统 V{self.system_version}")
        while True:
            print()
            print("*************************************************")
            print("1.添加学生 2.修改学生 3.查询学生 4.删除学生 5.退出系统")
            print("*************************************************")
            menu = int(input("请选择菜单"))
            match menu:
                case 1:
                    self.add_student()
                case 2:
                    self.update_student()
                case 3:
                    print(self.students )
                case 4:
                    # print("请输入要删除学生的姓名：")
                    name = input("请输入要删除学生的姓名：")
                    del self.students[name]
                    print(self.students)
                case 5:
                    break
                case _:
                    print("请重新输入")

if __name__ == "__main__":
    # s1 = Student("张三", 99,80,100)
    # # s1.update_score(math=100)
    # # print(s1)
    edu_management = EduManagement()
    # edu_management.add_student(s1)
    # s2 = Student("王五", 80, 90, 60)
    # edu_management.add_student(s2)
    # s3 = Student("张三", 100, 100, 100)
    # edu_management.update_student(s3)

    edu_management.run()
