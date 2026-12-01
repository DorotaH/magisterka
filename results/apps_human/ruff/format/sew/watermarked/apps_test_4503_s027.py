h, n = map(int, input().split())
li = list(map(int, input().split()))
if not h <= sum(li):
    print("No")
else:
    print("Yes")
