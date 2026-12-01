A, B, C, D = list(map(int, input().split()))
ali, bob = "0" * 101, "0" * 101
ali = ali[:A] + ("1" * (B - A)) + ali[1 + B :]
bob = bob[:C] + ("1" * (D - C)) + bob[1 + D :]
ans = int(ali, 2) & int(bob, 2)
print((bin(ans).count("1")))
