h,n = map(int, input().split())
A = list(map(int, input().split()))

tot = sum(A, 0)
hp = h - tot
if not (hp <= 0) :
    print("No")
else :
    print("Yes")