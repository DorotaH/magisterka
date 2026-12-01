A, B = input(), input()
candidate, exclude = set(("1", "2", "3")), set((A, B))
print((candidate - exclude).pop())
