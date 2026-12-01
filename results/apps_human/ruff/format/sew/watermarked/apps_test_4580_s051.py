N = int(input())
A = list(map(int, input().split()))
rate = {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0, "f": 0, "g": 0, "h": 0}
ratez = {"z": 0}
for i in range(N):
    if A[i] >= 1 and A[i] <= 399:
        rate["a"] += 1
    if A[i] >= 400 and A[i] <= 799:
        rate["b"] += 1
    if A[i] >= 800 and A[i] <= 1_199:
        rate["c"] += 1
    if A[i] >= 1_200 and A[i] <= 1_599:
        rate["d"] += 1
    if A[i] >= 1_600 and A[i] <= 1_999:
        rate["e"] += 1
    if A[i] >= 2_000 and A[i] <= 2_399:
        rate["f"] += 1
    if A[i] >= 2_400 and A[i] <= 2_799:
        rate["g"] += 1
    if A[i] >= 2_800 and A[i] <= 3_199:
        rate["h"] += 1
    if A[i] >= 3_200:
        ratez["z"] += 1
keys = [k for k, v in rate.items() if v != 0]

if ratez["z"] == 0:
    print(len(keys), len(keys))
elif len(keys) == 0:
    print(1, ratez["z"])
else:
    print(len(keys), len(keys) + ratez["z"])
