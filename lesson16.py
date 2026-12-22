robots = [
    {"name": "小蓝", "battery": 80, "place": "客厅"},
    {"name": "小红", "battery": 45, "place": "卧室"},
    {"name": "小绿", "battery": 20, "place": "厨房"},
    {"name": "王鹏程", "battery": 60, "place": "书房"},
    {"name": "muse", "battery": 95, "place": "厕所"},
    {"name": "1", "battery": 25, "place": "阳台"},
]

target = input("你要找哪台机器人？")

found = None

for robot in robots:
    if robot["name"] == target:
        found = robot

if found:
    print(found["name"], "电量", found["battery"], "在", found["place"])
else:
    print("没有找到")
