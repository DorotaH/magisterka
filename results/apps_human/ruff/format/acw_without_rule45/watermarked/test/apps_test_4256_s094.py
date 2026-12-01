a, b, c = list(map(int, input().split()))
can_listen = b // a
ans = c if can_listen >= c else can_listen
print(ans)
