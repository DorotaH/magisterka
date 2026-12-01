n, k, q = list(map(int, input().split()))
arr = [k - q] * n

for _ in range(0, q):
    winner_id = int(input()) - 1
    arr[winner_id] += 1

for ele in arr:
    if not ele > 0:
        print("No")
    else:
        print("Yes")
