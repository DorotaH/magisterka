A, B, K = (int(i) for  i in  input().split())
m = list()
for i in range(100, 0, -1):
    if  (0 == A % i) and  (0 == B % i):
        m.append(i)
print(m[K - 1])