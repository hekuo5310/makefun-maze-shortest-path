#!/usr/bin/env python3
"""Bidirectional Bytes: shortest path through grid mazes, fast.

Each maze block keeps its newlines, so the byte grid has stride
C+1 and the newline column acts as a wall that stops row wrap.
Search runs from both ends, always expanding the smaller frontier
one whole level at a time; marks live in a bytearray and distances
in two int lists. A meeting edge gives a candidate answer, and the
search stops once the two frontier depths prove nothing shorter
can still appear. Unreachable mazes answer -1. Single-row and
single-column mazes fall out of the same stride arithmetic,
with the bounds check guarding the first and last rows.
"""
import os


def solve(block):
    """Shortest S->E moves in one maze block (bytes, rows joined by LF)."""
    stride = block.find(b"\n") + 1
    block = block.replace(b"\n", b"#")  # newline column becomes wall
    if stride == 0:  # single row, no newline at all
        stride = len(block) + 1
    start = block.find(83)  # 'S'
    goal = block.find(69)   # 'E'
    n = len(block)
    mark = bytearray(n)          # 1 = from S, 2 = from E
    dist_s = [-1] * n
    dist_e = [-1] * n
    mark[start] = 1
    mark[goal] = 2
    dist_s[start] = 0
    dist_e[goal] = 0
    front_s = [start]
    front_e = [goal]
    depth_s = 0
    depth_e = 0
    best = -1
    wall = 35  # '#'
    while front_s and front_e:
        if best >= 0 and depth_s + depth_e + 1 >= best:
            break
        if len(front_s) <= len(front_e):
            depth_s += 1
            nxt = []
            append = nxt.append
            for cell in front_s:
                for nb in (cell - 1, cell + 1, cell - stride, cell + stride):
                    if nb < 0 or nb >= n or block[nb] == wall:
                        continue
                    m = mark[nb]
                    if m == 1:
                        continue
                    if m == 2:
                        cand = depth_s + dist_e[nb]
                        if best < 0 or cand < best:
                            best = cand
                        continue
                    mark[nb] = 1
                    dist_s[nb] = depth_s
                    append(nb)
            front_s = nxt
        else:
            depth_e += 1
            nxt = []
            append = nxt.append
            for cell in front_e:
                for nb in (cell - 1, cell + 1, cell - stride, cell + stride):
                    if nb < 0 or nb >= n or block[nb] == wall:
                        continue
                    m = mark[nb]
                    if m == 2:
                        continue
                    if m == 1:
                        cand = depth_e + dist_s[nb]
                        if best < 0 or cand < best:
                            best = cand
                        continue
                    mark[nb] = 2
                    dist_e[nb] = depth_e
                    append(nb)
            front_e = nxt
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = [str(solve(block)) for block in data.rstrip(b"\n").split(b"\n\n")]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
