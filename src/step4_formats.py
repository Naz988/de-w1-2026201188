import sys, os, time, statistics as st
import pandas as pd

path = sys.argv[1]; base = path.replace(".csv", "")
df = pd.read_csv(path, dtype={"amount": str})
df["amount"] = df["amount"].str.replace(",", ".").astype(float)

def med(fn):
    ts = []
    for _ in range(3):
        t = time.perf_counter(); fn(); ts.append(time.perf_counter() - t)
    return round(st.median(ts), 3)

fmts = {
  "jsonl": (f"{base}.jsonl",
            lambda p: df.to_json(p, orient="records", lines=True, force_ascii=False),
            lambda p: pd.read_json(p, lines=True),
            lambda p: pd.read_json(p, lines=True)[["amount"]]),
  "parquet_snappy": (f"{base}_snappy.parquet",
            lambda p: df.to_parquet(p, compression="snappy"),
            lambda p: pd.read_parquet(p),
            lambda p: pd.read_parquet(p, columns=["amount"])),
  "parquet_zstd": (f"{base}_zstd.parquet",
            lambda p: df.to_parquet(p, compression="zstd"),
            lambda p: pd.read_parquet(p),
            lambda p: pd.read_parquet(p, columns=["amount"])),
}
print("csv MB", round(os.path.getsize(path) / 1e6, 1))
for name, (p, w, r, ra) in fmts.items():
    wt = med(lambda: w(p))
    print(name, "MB", round(os.path.getsize(p) / 1e6, 1),
          "yazma", wt, "tam oxu", med(lambda: r(p)), "amount oxu", med(lambda: ra(p)))
