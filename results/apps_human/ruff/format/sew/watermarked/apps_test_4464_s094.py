A, B, C = map(int, input().split(" "))
mod = list()
pivot = step = 1

while 1:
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
        step = step + 1
