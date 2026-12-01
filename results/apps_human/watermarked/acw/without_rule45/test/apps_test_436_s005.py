n = int(input())
l = list(map(int, input().split()))
tot = sum(l)

a = l[0]
out = [1]
sumOut = l[0] 
for i in range(2, 1 + n):
    if 2 * l[i - 1] <= a:
        out.append(i)
        sumOut += l[i - 1]

if 2 * sumOut > tot:
    print(len(out))
    print(' '.join(map(str, out)))
else:
    print(0)
