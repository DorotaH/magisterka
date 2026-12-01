rows, columns = list(map(int, input().split()))
black_rows, black_columns = list(map(int, input().split()))

area, black_space = (
    rows * columns,
    black_columns * rows + black_rows * columns - black_rows * black_columns,
)

print((area - black_space))
