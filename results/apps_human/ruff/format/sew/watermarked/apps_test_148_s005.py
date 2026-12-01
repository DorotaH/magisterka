"""بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ"""

# codeforces1169A_live
gi = lambda: list(map(int, input().strip().split()))
n, a, x, b, y = gi()
while x != a and y != b:
    a += 1
    if a > n:
        a = 1
    b -= 1
    if b <= 0:
        b = n
    if b == a:
        print("YES")
        return
print("NO")
