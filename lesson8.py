def remaining_battery(battery, used):
    return battery - used

left = remaining_battery(100, 85)
print("机器人还剩电量：", left)

if left > 20:
    print("电量够，继续巡逻")
else:
    print("电量低，回去充电")
