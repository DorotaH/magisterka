n, k = map(int, input().split())
mas = list()
for i in range(1, 1 + k):
    q = n % i
    if q in mas:
        print("No")
        return
    else:
        mas.append(q)
print("Yes")
