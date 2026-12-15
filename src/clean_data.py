import re
from pathlib import Path
import pandas as pd

EVENTS = "SUBMIT QUEUE ENABLE SCHEDULE EVICT FAIL FINISH KILL LOST UPDATE_PENDING UPDATE_RUNNING".split()

def clean_cluster(path):
    rows = []
    for line in path.read_text().splitlines():
        m = re.fullmatch(r"Processed (\d+) files: (.+)", line.strip())
        if m:
            counts = {k: int(v) for k,v in re.findall(r"(\w+): (\d+)", m[2])}
            if set(counts) != set(EVENTS):
                raise ValueError(f"Unexpected schema: {path}")
            rows.append({"batch": int(m[1]), **counts})
    df = pd.DataFrame(rows).set_index("batch")
    if df.empty or list(df.index) != list(range(1,len(df)+1)):
        raise ValueError(f"Missing or unordered batches: {path}")
    delta = df.diff()
    delta.iloc[0] = df.iloc[0]
    if (delta < 0).any().any():
        raise ValueError(f"Negative event increments: {path}")
    delta = delta.astype("int64").reset_index()
    delta.insert(0,"cluster",path.stem.split("_")[-1])
    return delta

def main():
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    paths = sorted(args.source.glob("event_counts_*.txt"))
    if not paths:
        raise FileNotFoundError("No cluster files found")
    df = pd.concat([clean_cluster(path) for path in paths],ignore_index=True)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    df.to_csv(args.output,index=False)
    print(df.shape)
    print(df.isna().sum())
if __name__ == "__main__":
    main()
