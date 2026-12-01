n, m = list(map(int, input().split()))
chests, keys = list(map(int, input().split())), list(map(int, input().split()))

even_chests, odd_chests = sum((x + 1) % 2 for x in chests), sum((x) % 2 for x in chests)
even_keys, odd_keys = sum((x + 1) % 2 for x in keys), sum((x) % 2 for x in keys)
print(min(even_chests, odd_keys) + min(odd_chests, even_keys))
