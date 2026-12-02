n, k, q = map(int, input().split())
l = [0] * n
for i in range(q):
    l[int(input())-1]+=1
for j in range(n):
    if not l[j] > q-k:
        print("No")
    else:
        print("Yes")