# Word ladder: bidirectional BFS over a wildcard-pattern index.
# Words are bytes; patterns replace one position with b'*'.
# START need not be in the dictionary; END must be (unless START == END).
import os, sys
from collections import deque

def _shortest(start, end, words):
    if start == end:
        return 0
    word_set = set(words)
    if end not in word_set:
        return -1
    L = len(start)
    # pattern -> words matching it (only dictionary words)
    index = {}
    for w in words:
        for i in range(L):
            index.setdefault(w[:i] + b'*' + w[i + 1:], []).append(w)
    # Quick win: direct one-letter change.
    if sum(1 for a, b in zip(start, end) if a != b) == 1:
        return 1
    dist_f = {start: 0}
    dist_b = {end: 0}
    front_f = [start]
    front_b = [end]
    df = db = 0  # distance of the current frontiers
    best = None
    while front_f and front_b:
        if best is not None and df + db + 1 >= best:
            break
        if len(front_f) <= len(front_b):
            front, dist, other = front_f, dist_f, dist_b
            expanding_f = True
        else:
            front, dist, other = front_b, dist_b, dist_f
            expanding_f = False
        d = (df if expanding_f else db) + 1
        new_front = []
        for w in front:
            for i in range(L):
                for nb in index.get(w[:i] + b'*' + w[i + 1:], ()):
                    if nb in dist or nb == w:
                        continue
                    if nb in other:
                        cand = d + other[nb]
                        if best is None or cand < best:
                            best = cand
                    else:
                        dist[nb] = d
                        new_front.append(nb)
        if expanding_f:
            front_f = new_front
            df = d
        else:
            front_b = new_front
            db = d
    return best if best is not None else -1

def solve_text(data):
    toks = data.split()
    if not toks:
        return ""
    pos = 0
    out = []
    while pos < len(toks):
        t = int(toks[pos]); pos += 1
        for _ in range(t):
            start = toks[pos]; end = toks[pos + 1]
            n = int(toks[pos + 2]); pos += 3
            words = toks[pos:pos + n]; pos += n
            out.append(str(_shortest(start, end, words)))
    return "\n".join(out) + ("\n" if out else "")

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(in_dir):
        for name in sorted(os.listdir(in_dir)):
            if not name.endswith(".in"):
                continue
            with open(os.path.join(in_dir, name), "rb") as fh:
                data = fh.read()
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(solve_text(data))
        return
    sys.stdout.write(solve_text(sys.stdin.buffer.read()))

if __name__ == "__main__":
    main()
