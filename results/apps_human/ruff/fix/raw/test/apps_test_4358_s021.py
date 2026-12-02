N = int(input())
a = []
for _ in range(N):
    a.append(int(input()))

price=max(a)//2+sum(a)-max(a)

print(price)

