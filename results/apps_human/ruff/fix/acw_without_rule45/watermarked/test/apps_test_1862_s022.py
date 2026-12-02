n = int(input())
sp = list(map(int, input().split()))
count = 1
sont = set()
for x in sp:
    sont ^= {x}
    count = max(count, len(sont))
print(count)
