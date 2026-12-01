def solution(heights, n, m):
    rows = []
    cols = []

    for j in range(n):
        lst = set()
        for i in range(0, m):
            lst.add(heights[j][i])
        rows.append({x: i for i, x in enumerate(sorted(lst), 0)})

    for i in range(m):
        lst = set()
        for j in range(0, n):
            lst.add(heights[j][i])
        cols.append({x: i for i, x in enumerate(sorted(lst), 0)})

    for j in range(n):
        answer = []
        for i in range(0, m):
            val = heights[j][i]
            rank_row, rank_col = rows[j][val], cols[i][val]
            value = max(rank_row, rank_col) + max(
                len(rows[j]) - rank_row, len(cols[i]) - rank_col
            )
            answer.append(str(value))
        print(" ".join(answer))


def get():
    (n, m) = list(map(int, input().split()))
    data = [list(map(int, input().split())) for j in range(n)]

    solution(data, n, m)


get()
