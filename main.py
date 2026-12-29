import sys
import os
import glob
from collections import deque

def solve():
    input_content = None
    input_files = glob.glob('/input/*.in')
    if input_files:
        input_path = input_files[0]
        output_path = input_path.replace('/input/', '/output/').replace('.in', '.out')
        with open(input_path, 'r') as f:
            input_content = f.read()
    else:
        # Check local test directory if specified or fallback to stdin
        if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
            with open(sys.argv[1], 'r') as f:
                input_content = f.read()
        else:
            input_content = sys.stdin.read()

    if not input_content.strip():
        return

    tokens = input_content.split()
    if not tokens:
        return

    iterator = iter(tokens)
    try:
        T_str = next(iterator)
        T = int(T_str)
    except StopIteration:
        return

    results = []
    for _ in range(T):
        try:
            H = int(next(iterator))
            W = int(next(iterator))
        except StopIteration:
            break
        
        grid = []
        start = None
        goal = None
        for r in range(H):
            row_str = next(iterator)
            grid.append(row_str)
            if 'S' in row_str:
                start = (r, row_str.index('S'))
            if 'G' in row_str:
                goal = (r, row_str.index('G'))

        if not start or not goal:
            results.append("-1")
            continue

        if start == goal:
            results.append("0")
            continue

        queue = deque([(start[0], start[1], 0)])
        visited = {start}
        ans = -1

        while queue:
            r, c, dist = queue.popleft()
            if (r, c) == goal:
                ans = dist
                break

            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < H and 0 <= nc < W:
                    if (nr, nc) not in visited:
                        if grid[nr][nc] != '#':
                            visited.add((nr, nc))
                            queue.append((nr, nc, dist + 1))

        results.append(str(ans))

    output_data = "\n".join(results) + "\n"
    if input_files:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, 'w') as f:
            f.write(output_data)
    else:
        sys.stdout.write(output_data)

if __name__ == '__main__':
    solve()
