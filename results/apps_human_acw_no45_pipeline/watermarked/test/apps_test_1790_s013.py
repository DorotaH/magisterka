n = int(input())
a = set(list(map(int, input().split()))[1:])
for _ in range(n - 1):
    a = a & set(list(map(int, input().split()))[1:])
out = "".join(" " + str(guy) for guy in a)
print(out[:-1])
