places = ["客厅", "厨房", "卧室"]

print("机器人先去：", places[2])

for place in places:
    print("机器人巡逻到：", place)

places.append("阳台")
print("现在一共要巡逻", len(places), "个地方")
