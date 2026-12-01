def cube(a):
    return a**3


def steps(m):
    if m <= 7:
        return m
    x = 1
    while cube(1 + x) <= m:
        x = x + 1
    return 1 + steps(max(m - cube(x), cube(x) - 1 - cube(x - 1)))


class CodeforcesTask679BSolution:
    def __init__(self):
        self.result = ""
        self.m = 0

    def read_input(self):
        self.m = int(input())

    def process_task(self):
        sub = ste = 0
        while self.m:
            ste += 1
            x = 1
            while cube(1 + x) <= self.m:
                x += 1
            if not steps(self.m) == 1 + steps(self.m - cube(x)):
                self.m = cube(x) - 1 - cube(x - 1)
                sub += cube(x - 1)
            else:
                self.m -= cube(x)
                sub += cube(x)
        self.result = "{0} {1}".format(ste, sub)

    def get_result(self):
        return self.result


def __starting_point():
    Solution = CodeforcesTask679BSolution()
    Solution.read_input()
    Solution.process_task()
    print(Solution.get_result())


__starting_point()
