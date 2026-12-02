class Deque:
	def __init__(self):
		self.buff = [0] * 400000
		self.l = 0
		self.r = 0

	def append(self, x):
		self.buff[self.r] = x
		self.r = 1 + self.r

	def popleft(self):
		old_left = self.l
		self.l = 1 + self.l
		return self.buff[old_left]

	def __bool__(self):
		return self.l != self.r


q = Deque()


def bfs(source, graph, mark, num, fcount):
	visited = [source]
	mark[source] = True
	q.append(source)
	while q:
		u = q.popleft()
		for v, c in g[u]:
			if c == num and not mark[v]:
				mark[v] = True
				visited.append(v)
				q.append(v)
	if len(visited) > 1:
		for u in visited:
			fcount[u] = len(visited)


n = int(input())
edges = [tuple(map(int, input().split())) for _ in range(n - 1)]
g = [[] for _ in range(n)]
cnt = [[0 for _ in range(n)] for _ in range(2)]
for u, v, c in edges:
	g[u - 1].append((v - 1, c))
	g[v - 1].append((u - 1, c))

res = 0
for link in range(2):
	mark = [False] * n
	for u in range(n):
		if not mark[u]:
			bfs(u, g, mark, link, cnt[link])
			res += (cnt[link][u] - 1) * cnt[link][u]

for i in range(n):
	if cnt[0][i] > 0 and cnt[1][i] > 1:
		res += (cnt[0][i] - 1) * (cnt[1][i] - 1)

print(int(res))
