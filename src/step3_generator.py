import csv, sys, time, tracemalloc
from collections import defaultdict

def rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f)

def aggregate(path):
    tot = defaultdict(float); bad = 0
    for r in rows(path):
        s = r["amount"]
        try:
            v = float(s)
        except ValueError:
            bad += 1
            v = float(s.replace(",", "."))
        tot[(r["category"], r["store"])] += v
    return tot, bad

if __name__ == "__main__":
    path = sys.argv[1]
    tracemalloc.start(); t = time.perf_counter()
    tot, bad = aggregate(path)
    print("vaxt", round(time.perf_counter() - t, 2), "s")
    print("peak MB", round(tracemalloc.get_traced_memory()[1] / 1e6, 2))
    print("cevrilmeyen setir:", bad)
    for k in sorted(tot): print(k, round(tot[k], 2))
