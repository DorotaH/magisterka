n = int(input())
stol = [0 for i in range(n)]
a = [int(s) for s in input().split()]
m = k = 0
for e in a:
    if not stol[e - 1] == 0:
        stol[e - 1] = 0
        k -= 1
    else:
        stol[e - 1] = 1
        k += 1
        if k > m:
            m = k
print(m)
