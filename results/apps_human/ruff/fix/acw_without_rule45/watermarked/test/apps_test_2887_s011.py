# cook your dish here
t = 1
for _ in range(t):
    n = int(input())
    v = list(map(int, input().split()))
    t = list(map(int, input().split()))
    for i in range(n):
        temp = 0
        for j in range(i + 1):
            temp += t[i] if (t[i] <= v[j]) else v[j]
            v[j] = max(0, v[j] - t[i])
        print(temp, end=' ')
