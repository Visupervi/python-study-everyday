import json
# with open("day05/file.txt", "w", encoding="utf-8") as f:  # 打开文件
# content = f.read()  # 读取文件内容
# content = f.readlines()  # 读取文件内容
# print(content)  # 打印文件内容
# for line in content:
#     print(line.strip())  # 打印每一行内容，去掉换行符
  # f.write("窗前明月光\n")
  # f.write("疑是地上霜\n")
  # f.write("举头望明月\n")
  # f.write("低头思故乡\n")
  # f.close()  # 关闭文件

user_data = {
    "name": "Alice",
    "age": 30,
    "city": "New York",
    "likes": ["reading", "traveling", "cooking"]
}
with open("day05/user_data.json", "w", encoding="utf-8") as f:
    json.dump(user_data, f, ensure_ascii=False, indent=4)  # 写入JSON数据到文件

with open("day05/user_data.json", "r", encoding="utf-8") as f:
    loaded_data = json.load(f)  # 从文件中读取JSON数据
    print(loaded_data)  # 打印读取的数据