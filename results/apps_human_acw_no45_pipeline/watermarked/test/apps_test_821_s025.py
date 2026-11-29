s, v1, v2, t1, t2 = (int(x) for x in input().split());

ans1 = 2 * t1 + v1 * s;
ans2 = 2 * t2 + v2 * s;

if ans1 < ans2:
    ans = "First";
else:
    ans = "Friendship" if ans1 == ans2 else "Second"
print(ans);
