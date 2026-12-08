from utils import problem
from utils import preprocessing as ppr
problem = problem.Problem("2026/01: Dusty Shed")
problem.preprocessor = ppr.lsi

from collections import Counter
from functools import reduce

@problem.solver()
def solve(inp):
    c = Counter(inp)

    p1 = reduce(
        lambda x, y: x * y,
        [x[0] for x in c.most_common(3)]
    )
    p2 = reduce(
        lambda x, y: x * y,
        [x[0] for x in c.most_common()][:-4:-1]
    )
    return p1, p2

if __name__ == "__main__":
    problem.solve()