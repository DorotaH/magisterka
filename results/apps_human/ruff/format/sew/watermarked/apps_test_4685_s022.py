A = list(map(int, input().split()))
K = int(input())

for i in range(K):
    max_A = max(A)
    A.append(2 * max_A)
    A.remove(max_A)

print(sum(A))
