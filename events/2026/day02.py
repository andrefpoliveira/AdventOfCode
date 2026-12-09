from utils import problem
from utils import preprocessing as ppr
problem = problem.Problem("2026/02: Fulminating Farmland")
problem.preprocessor = ppr.I

from collections import Counter

WAYPOINTS = "roygbv"

# r r 0 6
# r y 0 2
# y r 2 6

def _rearrange_program(inp: str) -> str:
    wp = WAYPOINTS[0] + WAYPOINTS[:0:-1]
    c = Counter(inp)
    new_imp = ''.join(i*c[i] for i in wp)
    return new_imp

def _travel(program: str) -> int:
    d = 0
    w = {k: v for v, k in enumerate(WAYPOINTS)}
    for i in program:
        if w[i] == d % len(WAYPOINTS):
            d += len(WAYPOINTS)
        else:
            d += (w[i] - w[WAYPOINTS[d % len(WAYPOINTS)]]) % len(WAYPOINTS)
    return d

@problem.solver()
def solve(inp):
    p1 = _travel(inp)
    p2 = _travel(_rearrange_program(inp))

    return p1, p2


if __name__ == "__main__":
    problem.solve()