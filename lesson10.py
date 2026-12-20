robot = {
    "name": "小巡",
    "battery": 70,
    "place": "阳台"
}

print("移动前：", robot["place"], robot["battery"])

robot["place"] = "厨房"
robot["battery"] = robot["battery"] - 25

print("移动后：", robot["place"], robot["battery"])
