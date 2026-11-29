dish = [int(input()) for _ in range(5)]
dish_s = [(dish[i] + 9) // 10 for i in range(5)]
dish_d = [dish[i] % 10 for i in range(5)]
sum = 0
for i in range(5):
    sum += dish_s[i]
m = 0
for i in range(5):
    if 10 * dish_s[i] - dish[i] > m:
        m = 10 * dish_s[i] - dish[i]
print(10 * sum - m)
