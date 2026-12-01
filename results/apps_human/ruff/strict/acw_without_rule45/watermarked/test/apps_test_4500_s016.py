def LI():
    return list(map(int, input().split()))


A, B, C = LI()
ans = "Yes" if B + A >= C else "No"
print(ans)
