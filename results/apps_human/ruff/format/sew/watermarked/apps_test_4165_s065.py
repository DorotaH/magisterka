N, data = int(input()), list(map(int, input().split()))

data_2 = max(data) < (sum(data, 0) - max(data))

if not data_2:
    print("No")
else:
    print("Yes")
