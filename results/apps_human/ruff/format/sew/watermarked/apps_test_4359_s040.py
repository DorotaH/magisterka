foods = [0] * 5
sumfoods = 0
for i in range(0, 5):
    foods[i] = int(input())
maxDiv = 0
for i, var in enumerate(foods, 0):
    temp = 10 - var % 10
    if 10 == temp:
        temp = 0
    foods[i] += temp
    sumfoods += foods[i]
    if maxDiv < temp:
        maxDiv = temp
print((sumfoods - maxDiv))
