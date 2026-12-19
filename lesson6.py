battery = 100

while battery > 20:
    print("机器人巡逻中，电量：", battery)
    battery = battery - 10

print("电量低，机器人回去充电")
