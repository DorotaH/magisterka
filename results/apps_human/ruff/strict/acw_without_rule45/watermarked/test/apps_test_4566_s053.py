n, m = map(int, input().split())
road_list = []

for _ in range(m):
    a, b = input().split()
    road_list.extend((a, b))
for i in range(1, 1 + n):
    print(road_list.count(str(i)))
