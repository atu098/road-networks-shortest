#!/usr/bin/env python3
"""Fastest Python shortest paths over up to 32 weighted road maps.

Reads the only file in the input directory, answers every map with one
multi-source Dijkstra run, and writes one "reachable sum" line per map
to the matching file in the output directory.
"""

# Draft notes for these 32 road networks specifically:
# - All hubs enter at distance 0 together, so one Dijkstra pass
#   settles each node at its nearest-hub distance; a run per hub
#   would repeat the same roads up to ten times over.
# - Roads are directed, may repeat, and may loop to their start, so
#   nothing is deduplicated: a parallel road matters only when it
#   improves a distance, and a self-loop never can (lengths >= 0).
# - Each road packs into one int, target shifted past the length
#   (lengths fit under 2**20), so adjacency holds plain ints rather
#   than a tuple allocated for every one of 25,000 roads.
# - Heap entries pack likewise, distance shifted past the node
#   (nodes fit under 2**13); stale entries are skipped against the
#   distance array and never counted twice.
# - Count and sum accumulate as nodes settle, stopping the moment
#   the last node settles to drop the stale heap tail; roadless and
#   all-hub maps answer directly with no adjacency or heap.
# - Input becomes ints in one C split-and-map pass, and _heapq/posix
#   replace heapq/os so no Python module recompiles each timed run.
# - Tiny-length maps use a Dial bucket ring (queued distances span
#   at most the longest road); a 200-road sample gates the max check.
from _heapq import heapify, heappop, heappush
import posix


def main():
    env = posix.environ
    raw_in = env.get(b"MAKEFUN_INPUT_DIR")
    raw_out = env.get(b"MAKEFUN_OUTPUT_DIR")
    in_dir = raw_in.decode() if raw_in else "/input"
    out_dir = raw_out.decode() if raw_out else "/output"
    name = posix.listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as fh:
        data = fh.read()
    a = list(map(int, data.split()))
    answers = []
    append = answers.append
    p = 1
    for _ in range(a[0]):
        n = a[p]
        m = a[p + 1]
        s = a[p + 2]
        p += 3
        hubs = a[p:p + s]
        p += s
        if m == 0:
            append(f"{s} 0")
            continue
        if s == n:
            append(f"{n} 0")
            p += 3 * m
            continue
        adj = [[] for _ in range(n)]
        end = p + 3 * m
        sample_end = p + 600
        if sample_end > end:
            sample_end = end
        if max(a[p + 2:sample_end:3]) <= 16:
            max_w = max(a[p + 2:end:3])
        else:
            max_w = 17
        [adj[u].append(v << 20 | w)
         for u, v, w in zip(a[p:end:3], a[p + 1:end:3], a[p + 2:end:3])]
        p = end
        dist = [1 << 62] * n
        for h in hubs:
            dist[h] = 0
        count = 0
        total = 0
        if max_w <= 16:
            width = max_w + 1
            buckets = [[] for _ in range(width)]
            buckets[0] = list(hubs)
            pending = s
            cur = 0
            idx = 0
            while pending:
                bucket = buckets[idx]
                if not bucket:
                    cur += 1
                    idx += 1
                    if idx == width:
                        idx = 0
                    continue
                u = bucket.pop()
                pending -= 1
                if dist[u] != cur:
                    continue
                count += 1
                total += cur
                if count == n:
                    break
                for e in adj[u]:
                    v = e >> 20
                    nd = cur + (e & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        buckets[nd % width].append(v)
                        pending += 1
        else:
            heap = hubs
            heapify(heap)
            push = heappush
            pop = heappop
            while heap:
                code = pop(heap)
                d = code >> 13
                u = code & 8191
                if d != dist[u]:
                    continue
                count += 1
                total += d
                if count == n:
                    break
                for e in adj[u]:
                    v = e >> 20
                    nd = d + (e & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, nd << 13 | v)
        append(f"{count} {total}")
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(out_dir + "/" + out_name, "w", encoding="utf-8") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
