import random
from unittest import case

# def print_hello(str):
#     print(str)
#
# if __name__ == '__main__':
#     print_hello('world wold')

# 学习笔记
# .venv保证每一个python项目都是独立的
# 数据的存储与运算
# 1. 字面量和变量
# 字面量是固定值


# 2

# name = input("请输入你的名字：")
# print(f"欢迎你:{name}")
# total = 100000
# pwd = input("请输入密码：")
# print(f"密码{pwd}正确")
# count = input("请输入取款值：")
# print(f"剩余:{total - int(count)}")

# print(f"{10/5}")
# x = float(input("请输入x的值"))
# y = float(input("请输入y的值"))
# print(f"{x - y}")
# print(f"{x + y}")
# year = int(input("请输入年份："))
#
# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print(f"您输入的{year}是闰年")
# else:
#     print(f"您输入的{year}是平年")
# width = int(input("请输入宽度:"))
# height = int(input("请输入高度:"))

# for row in range(height):
#     for col in range(width):
#         print("*", end="")
#     print("")

# 打印99乘法表
# for i in range (1, 10):
#     for j in range (1, i+1):
#         print(f"{i} x {j} = {i * j}", end="\t")
#     print()

# while True:
#     name = input('please input your name:')
#     pwd = input('please input your password:')
#     if name == "" or pwd == "":
#         print("name or password error")
#         continue
#     if name == 'admin' and pwd == '123456':
#         print("login success")
#         break
#     elif name == 'root' and pwd == '666666':
#         print("login success")
#         break
#     else:
#         print("login failed, please input again")

# seed = random.randint(1,100)
#
# while True:
#     num = int(input("请输入数字："))
#     if num > seed:
#         print("大了")
#         continue
#     elif num < seed:
#         print("小了")
#         continue
#     else:
#         print("猜对了")
#         break
# 列表，字符串，tuple, set,
# 列表推导式 [要插入的值 for i in 列表]
# 列表推导式 [要插入的值 for i in 列表 if 条件]
# num_list = [i**2 for i in range(1,21)]
# print(num_list)

# num_list = [12,32,45,77,80,92,33,57,97,98,110,111,122]
# new_list = [i**2 for i in num_list if i%2 == 0]
# print(new_list)

# str = "hellow world"
# print(str.find('w'))
# print(str.find('world'))

# football_set = {"王林", "韩立", "厉飞雨","紫灵","南宫婉","铁牛","乌丑","元瑶", "魏无涯", "温天仁", "李化元"}
# basketball_set = {"张铁","墨居仁", "韩立","红蝶", "天运子"}
# french_set = {"张铁","墨居仁", "韩立","红蝶", "天运子","许木", "厉飞雨", "陈平安", "陈十一"}
# art_set = {"张铁","墨居仁", "韩立","红蝶", "天运子","许木", "厉飞雨", "陈平安", "陈十一1"}
# all_list = [*football_set, *basketball_set, *french_set, *art_set]
# all_set = football_set | basketball_set | french_set | art_set
# # print(f"{all_set}")
#
# for item in all_set:
#     print(f"{item}选修了{all_list.count(item)}次课程")
# dict，键可以是任意不可变的类型，元组可以，list和set、dict不可以
# dict_info = {"name": "张三", "age": 18, "gender": "male"}
# print(dict_info["name"])
# print(dict_info["age"])
# print(dict_info.keys())
# print(dict_info.values())
# print(dict_info.items())

shopping_cart = {}
menu = '''
##########  购物车系统  ###########
#          1.加入购物车           #
#          2.编辑购物车           #
#          3.删除购物车           #
#          4.查询购物车           #
#          5.退出购物车           #
#################################
'''
print(menu)
while True:
    select_menu = input("请选择要执行的操作（1-5）:")

    match select_menu:
        case "1":
            goods_name = input("请输入商品名称：")
            goods_price = float(input("请输入价格："))
            goods_num = float(input("请输入商品数量:"))
            if goods_name not in shopping_cart:
                shopping_cart[goods_name] = {"price": goods_price, "num": goods_num, "total_price": goods_price * goods_num}
                print(shopping_cart)
            else:
                # shopping_cart[goods_name]["price"] += goods_price
                shopping_cart[goods_name]["num"] += goods_num
                shopping_cart[goods_name] = {"price": goods_price, "num": shopping_cart[goods_name]["num"],"total_price": goods_price * shopping_cart[goods_name]["num"]}
                print(shopping_cart)
        case "2":
            goods_name = input("请输入要修改的商品名称：")
            goods_price = float(input("请输入最新价格："))
            goods_num = float(input("请输入最新商品数量:"))
            if goods_name not in shopping_cart:
                print("你选择的商品不存在购物车中，请重新选择")
            else:
                shopping_cart[goods_name]["price"] = goods_price
                shopping_cart[goods_name]["num"] = goods_num
                shopping_cart[goods_name]["total_price"] = goods_price * goods_num
                print(shopping_cart)
        case "3":
            goods_name = input("请输入要删除的商品名称：")
            if goods_name not in shopping_cart:
                print("你要删除的商品不存在")
            else:
                del shopping_cart[goods_name]
                print(shopping_cart)
        case "4":

            for goods_name in shopping_cart:
                print(f"商品名：{goods_name}，商品价格：{shopping_cart[goods_name]["goods_price"]}, 商品数量{shopping_cart[goods_name]["goods_num"]}，总价：{shopping_cart[goods_name]["total_price"]}")
        case "5":
            break
        case _:
            print("其他操作")
