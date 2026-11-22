import os, time
from datasets import load_dataset

OUT = os.path.expanduser("~/ai-data")   # data lives OUTSIDE the git repo
os.makedirs(OUT, exist_ok=True)

print("=== Exercise 1: load GLUE MRPC and inspect 5 examples ===")
ds = load_dataset("nyu-mll/glue", "mrpc")
print(ds)
for row in ds["train"].select(range(5)):
    print(row["label"], "|", row["sentence1"][:60], "||", row["sentence2"][:60])

print("\n=== Exercise 2: stream C4 for 10 seconds ===")
stream = load_dataset("allenai/c4", "en", split="train", streaming=True)
count, start = 0, time.time()
for _ in stream:
    count += 1
    if time.time() - start > 10:
        break
print(f"Streamed {count:,} examples in 10 s without downloading the dataset (~300 GB)")

print("\n=== Exercise 3: CSV vs Parquet size ===")
train = ds["train"]
csv_path, pq_path = f"{OUT}/mrpc.csv", f"{OUT}/mrpc.parquet"
train.to_csv(csv_path)
train.to_parquet(pq_path)
csv_kb, pq_kb = os.path.getsize(csv_path) / 1024, os.path.getsize(pq_path) / 1024
print(f"CSV: {csv_kb:.0f} KB | Parquet: {pq_kb:.0f} KB | Parquet is {csv_kb/pq_kb:.1f}x smaller")
back = load_dataset("parquet", data_files=pq_path, split="train")
print("Rows before:", len(train), "| rows after reloading Parquet:", len(back))

print("\n=== Exercise 4: 70/15/15 split with a fixed seed ===")
def split(seed):
    a = train.train_test_split(test_size=0.30, seed=seed)
    b = a["test"].train_test_split(test_size=0.50, seed=seed)
    return a["train"], b["train"], b["test"]
tr, va, te = split(42)
print(f"Train {len(tr)} + Val {len(va)} + Test {len(te)} = {len(tr)+len(va)+len(te)} (original {len(train)})")
tr2, _, _ = split(42)
tr3, _, _ = split(7)
print("Same seed, same first row? ", tr[0]["idx"] == tr2[0]["idx"])
print("Different seed, same first row?", tr[0]["idx"] == tr3[0]["idx"])
