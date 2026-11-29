dishes = [int(input()) for i in range(5)]

wasted_times = list()
for dish in dishes:
    wasted_time = (10 - (dish % 10)) % 10
    wasted_times.append(wasted_time)

wasted_times.sort()
del  wasted_times[-1]

ans = sum(dishes) + sum(wasted_times)
print(ans)