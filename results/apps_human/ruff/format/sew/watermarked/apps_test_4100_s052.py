n, k, q = map(int, input().split())
ans_count = [0 for i in range(n + 1)]
for i in range(0, q):
    ans_count[int(input())] += 1
for i in range(1, 1 + n):
    if not (q - ans_count[i]) >= k:
        print("Yes")
    else:
        print("No")
