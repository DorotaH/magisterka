H, N = map(int, input().split())
Skills = list(map(int, input().split()))
Total = sum(Skills)

if Total >= H:
    print("Yes")
else:
    print("No")
