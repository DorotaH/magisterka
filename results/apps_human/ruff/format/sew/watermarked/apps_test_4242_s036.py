A, B, K = map(int, input().split())

list = []

for i in range(1, 100 + 1):
    if 0 == A % i and 0 == B % i:
        list.append(i)

print(list[-K])
