import os

in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = sorted(os.listdir(in_dir))[0]
with open(os.path.join(in_dir, name), "rb") as f:
    nums = list(map(int, f.read().split()))

n, m = nums[0], nums[1]

# Weight first so one tuple sort orders the graph; loops never join a
# tree, so drop them while building. (Packed-int edges measured slower.)
edges = [
    (nums[i + 2], nums[i], nums[i + 1])
    for i in range(2, 2 + 3 * m, 3)
    if nums[i] != nums[i + 1]
]
edges.sort()

parent = list(range(n))
size = [1] * n
total = 0
taken = 0
need = n - 1

for w, u, v in edges:
    if taken == need:
        break
    # Inline find with path halving for both ends.
    ru = u
    while parent[ru] != ru:
        parent[ru] = parent[parent[ru]]
        ru = parent[ru]
    rv = v
    while parent[rv] != rv:
        parent[rv] = parent[parent[rv]]
        rv = parent[rv]
    if ru == rv:
        continue
    if size[ru] < size[rv]:
        ru, rv = rv, ru
    parent[rv] = ru
    size[ru] += size[rv]
    total += w
    taken += 1

answer = total if taken == need else -1

os.makedirs(out_dir, exist_ok=True)
out_name = name.rsplit(".", 1)[0] + ".out" if "." in name else name + ".out"
path = os.path.join(out_dir, out_name)
with open(path, "w", encoding="utf-8") as f:
    f.write(str(answer) + "\n")
os.chmod(path, 0o644)
