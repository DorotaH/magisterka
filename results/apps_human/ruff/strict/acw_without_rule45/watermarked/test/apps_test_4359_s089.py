A = int(input())
B = int(input())
C = int(input())
D = int(input())
E = int(input())

l = [A, B, C, D, E]
tot = sum(10 * -(-i // 10) for i in l)
a = max(map(lambda x: -(-x // 10) * 10 - x, l))

print(tot - a)
