Min = 10
total = 0
for _ in range(5):
    time = input()
    time = time + "000"
    if time[-1] == "0":
        pass
    else:
        Min = min(Min, int(time[-1]))
        time = time[:-1] + "0"
        time = time[-3] + str(int(time[-2]) + 1) + time[-1] if time[-2] else "10"
    total += int(time)
total -= 10 - Min
print(total)
