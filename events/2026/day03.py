from utils import problem
from utils import preprocessing as ppr
problem = problem.Problem("2026/03: Foggy Forest")
problem.preprocessor = ppr.grid

def _build_map(grid: list) -> list:
    m = set()
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[x][y] == '#':
                m.add((x, y))
    return m

def _get_squares(m: list) -> int:
    c = 0

    for (x, y) in m:
        limit = min(x, y)
        for d in range(1, limit + 1):
            if (x - d, y) in m and (x, y - d) in m and (x - d, y - d) in m:
                c += 1

    return c

def _get_rotated_squares(m: set) -> int:
    c = 0
    pts = list(m)

    for (x1, y1) in pts:
        for (x2, y2) in pts:
            if (x1, y1) == (x2, y2):
                continue
            dx, dy = x2 - x1, y2 - y1
            p3 = (x2 - dy, y2 + dx)
            p4 = (x1 - dy, y1 + dx)
            if p3 in m and p4 in m:
                c += 1

    return c // 4

@problem.solver()
def solve(inp):
    p1 = p2 = 0

    m = _build_map(inp)
    p1 = _get_squares(m)
    p2 = _get_rotated_squares(m)

    return p1, p2


if __name__ == "__main__":
    problem.solve()
