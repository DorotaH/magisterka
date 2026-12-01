len_a, len_b = list(map(int, input().split()))

total_area, road = len_a * len_b, len_a + len_b - 1
print((total_area - road))
