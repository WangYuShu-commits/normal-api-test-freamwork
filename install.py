#使用其他源下载python有关资源
import os
yuan = {
    "阿里云":"https://mirrors.aliyun.com/pypi/simple/",
    "中国科技大学":"https://pypi.mirrors.ustc.edu.cn/simple/",
    "豆瓣(douban)":"https://pypi.douban.com/simple/",
    "清华大学":"https://pypi.tuna.tsinghua.edu.cn/simple/"
    }
def main():
    name = input("请输入目标名称：\n")
    print("\n")
    for i in yuan.items():
        print(i)
    xuan = int(input("\n\n请选择源:（数字）\n")) -1
    ru = "pip install " + name +" -i " + list(yuan.values())[xuan]
    a = os.popen(ru)
    print(a.read())
print("使用其他源下载python有关资源,输入''以停止程序。")
while True:
    main()
    x = input()
    if x == "":
        break
    else:
        continue