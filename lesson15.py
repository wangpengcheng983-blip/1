robots = [
    {"name": "小蓝", "battery": 80, "place": "客厅"},
    {"name": "小红", "battery": 45, "place": "卧室"},
    {"name": "小绿", "battery": 20, "place": "厨房"},
    {"name": "王鹏程", "battery": 60, "place": "书房"},
    {"name": "muse", "battery": 95, "place": "厕所"},
    {"name": "1", "battery": 25, "place": "阳台"},
]

total = 0

for robot in robots:
    total = total + robot["battery"]

average = total / len(robots)

print("总电量", total)
print("平均电量", average)
