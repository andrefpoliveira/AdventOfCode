from utils import problem
from utils import preprocessing as ppr
problem = problem.Problem("2026/05: Rhythmic Factory")
problem.preprocessor = ppr.ssv

from functools import cache


@cache
def apply_button(v: str, b: str, part2=False):
    if b == 'bksp':
        new_v = v[:-1]
    elif b.isdigit():
        new_v = b if v == "0" else v + b
    elif '*' in b:
        new_v = str(int(v) * int(b[1:]))
    elif '/' in b:
        new_v = str(int(v) // int(b[1:]))
    elif '->' in b:
        p1, p2 = b.split('->')
        new_v = v.replace(p1, p2)
    else:
        new_v = oct(int(v))[2:]

    if part2 and len(new_v) > 4:
        return v

    new_v = new_v if new_v else "0"
    return new_v


def calculate(btns, max_depth=None, part2=False):
    btn_labels = [b[1:-1] for b in btns]
    seen = {"0"}
    frontier = {"0"}
    depth = 0

    while frontier and (max_depth is None or depth < max_depth):
        next_frontier = set()
        for v in frontier:
            for b in btn_labels:
                nv = apply_button(v, b, part2)
                if nv not in seen:
                    seen.add(nv)
                    next_frontier.add(nv)
        frontier = next_frontier
        depth += 1

    return sum(int(v) for v in seen)


@problem.solver()
def solve(inp):
    return calculate(inp, max_depth=3), calculate(inp, part2=True)


if __name__ == "__main__":
    problem.solve()
