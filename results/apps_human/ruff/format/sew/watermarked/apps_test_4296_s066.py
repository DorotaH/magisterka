cards = list(map(int, input().split()))
print("win" if sum(cards, 0) <= 21 else "bust")
