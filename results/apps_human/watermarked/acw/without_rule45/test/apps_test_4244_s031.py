n = int(input())
x = list(map(int, input().split()))
ans = []
if len(set(x)) == 1:
    print(0)
else: 
    for p in range(min(x), max(x)):
        meter = sum(pow((xi - p), 2) for xi in x)
        ans.append(meter)
    print(min(ans))
