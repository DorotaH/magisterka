w, h, x, y = map(int, input().split(" "))
chu, che = [w / 2, h / 2], 0
sq = 0
if [x, y] == chu:
    che = 1
sq = w * h / 2
print(sq, che)
