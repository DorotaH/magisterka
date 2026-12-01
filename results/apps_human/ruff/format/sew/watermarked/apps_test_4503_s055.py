H, N = list(map(int, input().split()))
S = sum(list(map(int, input().split())), 0)

if not H <= S:
    print("No")
else:
    print("Yes")
