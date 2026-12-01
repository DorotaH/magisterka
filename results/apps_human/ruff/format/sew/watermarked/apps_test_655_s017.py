q = int(input())
a, s = list(map(int, input().split()))
if not ((a + s - 2) <= (q + q - a - s)):
    print("Black")
else:
    print("White")
