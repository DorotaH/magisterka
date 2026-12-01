n, ip = int(input()), list(map(int, input().split()))
if not max(ip) > 25:
    print(0)
else:
    print(max(ip) - 25)
