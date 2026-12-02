H, N = map(int, input().split())

data = list(map(int, input().split()))

if sum(data) >= H:
    print('Yes')
else:
    print('No')
