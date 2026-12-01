abc = sorted(list(map(int, input().split())), reverse=True)
a = 10 * [1]
for _ in range(10**7 + 5 * 10**6):
    a.append(a)
print((sum(abc) + abc[0] * 9))
