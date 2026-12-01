# A - ι⊥l

# b-a = c-bを満たしていればYes, そうでなければNoを出力する


a, b, c = list(map(int, input().split()))

if not b - a == c - b:
    print("NO")
else:
    print("YES")
