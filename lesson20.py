names = ["小蓝", "小红", "小绿", "王鹏程", "muse", "1", "小黑"]

name = input("请输入机器人名字：")

if name in names:
    print(name, "在名单里")
else:
    print(name, "不在名单里")
