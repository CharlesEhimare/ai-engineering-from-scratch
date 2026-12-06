# Trap 1: two names, one list
weights = [0.5, -1.2, 3.0]
alias = weights
alias[0] = 99.0
print("Trap 1:", weights, "<- changed through alias!")
safe = list(weights); safe[0] = 0.0
print("  fix: list() makes a copy:", weights, safe)

grid = [[0] * 3] * 2; grid[0][0] = 1
print("  grid trap:", grid, "<- both rows changed")
grid = [[0] * 3 for _ in range(2)]; grid[0][0] = 1
print("  grid fix: ", grid)

# Trap 2: mutable default argument
def add_bad(item, bucket=[]):
    bucket.append(item); return bucket
def add_good(item, bucket=None):
    if bucket is None: bucket = []
    bucket.append(item); return bucket
add_bad("a"); print("Trap 2:", add_bad("b"), "<- 'a' leaked in from the first call")
add_good("a"); print("  fix:", add_good("b"))

# Trap 3: a generator only runs once
data = (x * x for x in range(5))
for epoch in range(3):
    total = sum(data)
    print(f"Trap 3: epoch {epoch} saw total {total}")
print("  fix: make a NEW generator each epoch:",
      [sum(x * x for x in range(5)) for epoch in range(3)])
