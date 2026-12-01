l = [int(input()) for i in range(0, 5)]
lm = l
lm, lr = [(i + 9) // 10 * 10 for i in l], [10 - i % 10 if i % 10 != 0 else 0 for i in l]
print((sum(lm, 0) - max(lr)))
