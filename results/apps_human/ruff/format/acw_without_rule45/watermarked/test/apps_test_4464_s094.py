A, B, C = map(int, input().split(" "))
mod = []
pivot = 1
step = 1

while True:
    pivot = (A * step) % B
    if (A * step) % B == C:
        print("YES")
        # print('debug', step)
        break
    elif pivot in mod:
        print("NO")
        break
    else:
        mod.append(pivot)
        step = 1 + step
