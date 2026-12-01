H, N = map(int, input().split())
Skills = list(map(int, input().split()))
Total = sum(Skills, 0)

if not H <= Total:
    print("No")
else:
    print("Yes")
