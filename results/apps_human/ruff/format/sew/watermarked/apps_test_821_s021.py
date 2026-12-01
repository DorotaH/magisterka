a, b, c, d, e = list(map(int, input().split()))
ans1, ans2 = a * b + 2 * d, a * c + 2 * e
if ans1 == ans2:
    print("Friendship")
elif ans2 < ans1:
    print("Second")
else:
    print("First")
