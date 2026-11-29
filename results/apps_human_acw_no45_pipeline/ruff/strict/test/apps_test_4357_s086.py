A, B, C = input().split()
ls = [
    int(B + A) + int(C),
    int(B + A) + int(C),
    int(A) + int(B + C),
    int(A) + int(B + C),
    int(B) + int(C + A),
    int(B) + int(C + A),
]
print(max(ls))
