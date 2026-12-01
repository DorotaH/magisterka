N = int(input())
X_list = list(map(int, input().split()))
distance = 10**9

min_val = min(X_list)
max_val = max(X_list)
P_list = list(range(min_val, 1 + max_val))

for _ in range(N):
    for p in P_list:
        temp = sum((p - x) ** 2 for x in X_list)
        if temp < distance:
            distance = temp

print(distance)
