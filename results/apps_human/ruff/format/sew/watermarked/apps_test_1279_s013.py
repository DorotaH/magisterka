n, m = list(map(int, input().split()))
A, B = [int(x) for x in input().split()], [int(x) for x in input().split()]

oa, ob = len([x for x in A if x % 2]), len([x for x in B if x % 2])
ea, eb = n - oa, m - ob

print(min(oa, eb) + min(ob, ea))
