Q = int(input())
for _ in range(Q):
    s = [input().replace("2", "1") for _ in range(9)]
    for i in s:
        print(i)
