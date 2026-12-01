n, m = list(map(int, input().split()))
S = input()
S1 = input()
t = []
k = 0
V = ''
for i in range(m - n + 1):
    t1 = [j - i + 1 for j in range(i, i + n) if S1[j] != S[j - i]]
    t1 = [len(t1)] + t1
    t.append(t1)
t = sorted(t)
print(t[0][0])
print(*t[0][1:])
        
