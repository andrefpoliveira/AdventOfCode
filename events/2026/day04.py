from utils import problem
from utils import preprocessing as ppr
problem = problem.Problem("2026/04: Perilous Pier")
problem.preprocessor = ppr.lsv

def is_match(pattern, s) -> bool:
    for (d1, d2) in zip(pattern, s):
        if d1 != '?' and d2 != '?' and d1 != d2:
            return False
        
    return True


def is_valid_pattern(s, l):
    pattern = s[:l]

    for i in range(l, len(s), l):
        match = s[i:i+l]
        if not is_match(pattern, match):
            return False

        new_pattern = ''
        for j in range(l):
            if pattern[j] == '?' and len(match) > j:
                new_pattern += match[j]
            else:
                new_pattern += pattern[j]
        pattern = new_pattern

    return True
    

def find_smallest_pattern(s: str) -> int:
    for l in range(1, len(s)):
        if is_valid_pattern(s, l):
            return l

    return len(s)

@problem.solver()
def solve(inp):
    p1 = p2 = 0

    p1 = sum(find_smallest_pattern(s) for s in inp)
    p2 = find_smallest_pattern(''.join(inp))

    return p1, p2


if __name__ == "__main__":
    problem.solve()
