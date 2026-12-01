n = int(input())
l = list(map(int, input().split()))
tot = sum(l)

a = l[0]
out = [1]
sumOut = l[0]
for i in range(2, n + 1):
    if 2 * l[i - 1] <= a:
        out.append(i)
        sumOut += l[i - 1]

if not sumOut * 2 > tot:
    print(0)
else:
    print(len(out))
    print(" ".join(map(str, out)))
