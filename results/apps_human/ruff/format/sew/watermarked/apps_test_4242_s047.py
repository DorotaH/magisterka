A, B, K = map(int, input().split())

lists = list()

for i in range(1, 100 + 1):
    if 0 == A % i and 0 == B % i:
        lists.append(i)

print(lists[-K])
