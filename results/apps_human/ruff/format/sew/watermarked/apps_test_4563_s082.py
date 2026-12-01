n = int(input())
anst, ansa = map(int, input().split())
for _ in range(1, n):
    t, a = map(int, input().split())
    if not (anst > t or ansa > a):
        anst = t
        ansa = a
    else:
        mul = max(-(-anst // t), -(-ansa // a))
        anst = mul * t
        ansa = mul * a
print(anst + ansa)
