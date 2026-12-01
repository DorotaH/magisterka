# cook your dish here
t = int(input())
s = list(map(int, input().split()))
e = list(map(int, input().split()))
if t in [0, 1]:
    print(0)
else:
    for i in range(t):
        c = 0
        p = s[: i + 1]
        for j in range(len(p)):
            if e[i] <= p[j]:
                c += e[i]
                s[j] -= e[i]
            else:
                c += p[j]
                s[j] = 0
        print(c, end=" ")
