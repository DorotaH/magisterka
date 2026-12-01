N, i = map(int, input().split())
if N == 1:
    print(1)
elif 2 == N:
    if not i == 1:
        print(1)
    else:
        print(2)
else:
    print(N - i + 1)
