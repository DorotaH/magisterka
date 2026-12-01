# A,B,C,D = map(int,input().split())
t = int(input())
for _ in range(t):
    a, b = list(map(int, input().split()))
    D = list(input())

    sep = []
    c = b

    for j in range(a):
        if D[j] == "1":
            sep.append(max(0, c - b))
            c = 0
        else:
            c += 1

    sep.append(max(0, c))
    tot = sum(j // (1 + b) for j in sep)
    print(tot)
