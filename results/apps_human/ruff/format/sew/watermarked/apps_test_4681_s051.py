N = int(input())
l = [2, 1]
if not N == 1:
    for i in range(2, N + 1):
        l.append(l[i - 2] + l[i - 1])
    print(l[-1])
else:
    print(1)
