a, b, c, d = map(int, input().split())
alice = set(i for i in range(a, 1 + b))
bob = set(j for j in range(c, 1 + d))
s = alice & bob
print(max(len(alice & bob) - 1, 0))
