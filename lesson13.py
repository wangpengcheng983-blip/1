robots = [
    {"name": "小蓝", "battery": 80, "place": "客厅"},
    {"name": "小红", "battery": 45, "place": "卧室"},
    {"name": "小绿", "battery": 20, "place": "厨房"},
    {"name": "王鹏程", "battery": 60, "place": "书房"},
    {"name": "muse", "battery": 55, "place": "厕所"},
]

count = 0

for robot in robots:
    if robot["battery"] < 100:
        count = count + 1

print("需要充电的机器人有", count, "台")
