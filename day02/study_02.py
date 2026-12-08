# 函数
def out_line():
    print("_____________________")
def rectangle_area(h,w):
    """
    计算长方形的面积
    :param h: 高度
    :param w: 宽度
    :return: 面积
    """
    return h*w

area = rectangle_area(10,20)
print(area)
# 函数调用循环嵌套遵循先入后出的操作

def tringle_are(b,h):
    """
    计算三角形面积
    :param b: 底
    :param h: 高
    :return: 面积
    """
    return b*h / 2
print(tringle_are(20,30))

def count_aeiou(str):
    """
    计算字符串元音出现的个数aeiouAEIOU
    :param str:
    :return: 元音字母的个数
    """
    total = 0
    for ch in str:
        if ch in 'aeiou':
            total += 1
    return total
print(count_aeiou("hello python ojbk"))

def calc_score(score_list):
    max_score = max(score_list)
    min_score = min(score_list)
    avg_score = round(sum(score_list) / len(score_list), 1)
    return max_score, min_score, avg_score
print(calc_score([1,2,3,4,5]))
# 位置参数在前，关键词参数在后
# 不定长位置参数会封装到一个元组中
# 不定长关键字参数会封装到一个字典中

out_line1 = lambda : print("-------------------")

out_line1()

data_list =  ["c++","c","java","javascript","python","typescript","go","c#","php","rust"]
data_list.sort(key = lambda item: len(item), reverse = False)
print(data_list)