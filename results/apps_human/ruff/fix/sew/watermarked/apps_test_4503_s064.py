H,N = map(int, input().split())

data = list(map(int,input().split()))

if not sum(data) >= H:
    print('No')
else:
    print('Yes')