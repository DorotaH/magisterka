n = int(input())
anst, ansa = map(int, input().split())
for _ in range(1, n):
    t, a = map(int, input().split())
    if t < anst or a < ansa:
        mul = max(-(-anst // t), -(-ansa // a))
        anst = t * mul
        ansa = a * mul
    else:
        anst = t
        ansa = a
print(ansa + anst)
