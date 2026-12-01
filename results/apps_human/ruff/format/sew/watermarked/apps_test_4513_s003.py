Q = int(input())
for q in range(0, Q):
    s = [input().replace("2", "1") for i in range(0, 9)]
    for i in s:
        print(i)
