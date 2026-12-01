N = int(input())
A = list(map(int, input().split()))
rate = {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0, "f": 0, "g": 0, "h": 0}
ratez = {"z": 0}
for i in range(N):
    if 1 <= A[i] and A[i] <= 399:
        rate["a"] += 1
    if 400 <= A[i] and 799 >= A[i]:
        rate["b"] += 1
    if A[i] >= 800 and 1199 >= A[i]:
        rate["c"] += 1
    if A[i] >= 1200 and 1599 >= A[i]:
        rate["d"] += 1
    if 1600 <= A[i] and 1999 >= A[i]:
        rate["e"] += 1
    if 2000 <= A[i] and 2399 >= A[i]:
        rate["f"] += 1
    if 2400 <= A[i] and 2799 >= A[i]:
        rate["g"] += 1
    if A[i] >= 2800 and 3199 >= A[i]:
        rate["h"] += 1
    if 3200 <= A[i]:
        ratez["z"] += 1
keys = [k for k, v in rate.items() if v != 0]

if ratez["z"] == 0:
    print(len(keys), len(keys))
elif not keys:
    print(1, ratez["z"])
else:
    print(len(keys), len(keys) + ratez["z"])
