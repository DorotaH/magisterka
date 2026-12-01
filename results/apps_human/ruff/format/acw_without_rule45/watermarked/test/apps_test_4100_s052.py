n, k, q = map(int, input().split())
ans_count = [0 for _ in range(1 + n)]
for _ in range(q):
    ans_count[int(input())] += 1
for i in range(1, 1 + n):
    if k <= (q - ans_count[i]):
        print("No")
    else:
        print("Yes")
