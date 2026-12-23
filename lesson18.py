robots = [
    {"name": "小蓝", "battery": 80, "place": "客厅"},
    {"name": "小红", "battery": 45, "place": "卧室"},
    {"name": "小绿", "battery": 20, "place": "厨房"},
    {"name": "王鹏程", "battery": 60, "place": "书房"},
    {"name": "muse", "battery": 95, "place": "厕所"},
    {"name": "1", "battery": 25, "place": "阳台"},
]

for robot in robots:
    robot["battery"] = robot["battery"] + 30
    if robot["battery"] > 100:
        robot["battery"] = 100
    print(robot["name"], robot["battery"])
