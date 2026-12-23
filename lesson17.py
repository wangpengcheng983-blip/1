robots = [
    {"name": "小蓝", "battery": 80, "place": "客厅"},
    {"name": "小红", "battery": 45, "place": "卧室"},
    {"name": "小绿", "battery": 20, "place": "厨房"},
    {"name": "王鹏程", "battery": 60, "place": "书房"},
    {"name": "muse", "battery": 95, "place": "厕所"},
    {"name": "1", "battery": 25, "place": "阳台"},
]

low = []
high = []

for robot in robots:
    if robot["battery"] < 70:
        low.append(robot["name"])
    else:
        high.append(robot["name"])

print("低电量", low)
print("高电量", high)
