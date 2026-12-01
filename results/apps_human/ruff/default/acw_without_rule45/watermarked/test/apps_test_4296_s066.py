cards = list(map(int, input().split()))
print("win" if 21 >= sum(cards) else "bust")
