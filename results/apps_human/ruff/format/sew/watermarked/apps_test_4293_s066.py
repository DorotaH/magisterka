fly_times = [int(v) for v in input().split(" ")]

min_t = 10**9

for i in range(0, 3):
    result = 0
    for j in range(0, 3):
        if j == i:
            continue
        result += fly_times[j]
    if result < min_t:
        min_t = result


print(min_t)
