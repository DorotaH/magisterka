false = False
curr = []
names = int(input())
ppl = [input().split(" ") for i in range(names)]
order = list(map(str, input().split(" ")))
for i in range(names):
    if not i == 0:
        a = ppl[int(order[i]) - 1][0]
        b = ppl[int(order[i]) - 1][1]
        if curr[-1] <= min(a, b):
            curr.append(min(a, b))
        elif curr[-1] <= max(a, b):
            curr.append(max(a, b))
        else:
            false = True
    else:
        curr.append(min(ppl[int(order[i]) - 1]))
if not false:
    print("YES")
else:
    print("NO")
