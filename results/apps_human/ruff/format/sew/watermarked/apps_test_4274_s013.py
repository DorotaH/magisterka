from sys import stdin

nii, lnii = (
    lambda: map(int, stdin.readline().split()),
    lambda: list(map(int, stdin.readline().split())),
)

n, m = nii()
print("Yes" if n == m else "No")
