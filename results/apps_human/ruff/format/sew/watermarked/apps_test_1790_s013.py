n = int(input())
a = set(list(map(int, input().split()))[1:])
for i in range(0, n - 1):
    a = a & set(list(map(int, input().split()))[1:])
out = ""
for guy in a:
    out += str(guy) + " "
print(out[0:-1])
