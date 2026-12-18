import sys, time, tracemalloc, math
import pandas as pd, duckdb
from step3_generator import aggregate
path = sys.argv[1]

def pandas_chunks():
    tot = {}
    for ch in pd.read_csv(path, dtype={"amount": str}, chunksize=200_000):
        ch["amount"] = ch["amount"].str.replace(",", ".").astype(float)
        for k, v in ch.groupby(["category", "store"])["amount"].sum().items():
            tot[k] = tot.get(k, 0.0) + v
    return tot

def duck():
    q = f"""SELECT category, store, SUM(CAST(replace(amount, ',', '.') AS DOUBLE))
            FROM read_csv('{path}', header=true, all_varchar=true) GROUP BY 1,2"""
    return {(c, s): v for c, s, v in duckdb.sql(q).fetchall()}

res = {}
for name, fn in [("generator", lambda: aggregate(path)[0]),
                 ("pandas_chunk", pandas_chunks), ("duckdb", duck)]:
    tracemalloc.start(); t = time.perf_counter()
    res[name] = fn()
    print(name, "vaxt", round(time.perf_counter() - t, 2),
          "peak MB", round(tracemalloc.get_traced_memory()[1] / 1e6, 1))
    tracemalloc.stop()

a = res["generator"]
for n in ("pandas_chunk", "duckdb"):
    ok = all(math.isclose(a[k], res[n][k], rel_tol=1e-9) for k in a) and len(a) == len(res[n])
    print(n, "generator ile eynidir:", ok)
