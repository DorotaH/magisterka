from sys import stdin

nii, lnii = (
    lambda: map(int, stdin.readline().split()),
    lambda: list(map(int, stdin.readline().split())),
)

a, b, c = nii()
print("Yes" if a + b >= c else "No")
