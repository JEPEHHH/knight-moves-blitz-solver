#!/usr/bin/env python3
"""Knight Moves Blitz - BFS shortest knight path on a board.

Input (stdin): T, then for each case: H W, then H rows of chars.
  S = start, G = goal, . = open, # = blocked.
Output (stdout): one integer per case = min knight jumps from S to G, or -1.
"""

import sys
from collections import deque

KNIGHT_MOVES = [
    (-2, -1), (-2, 1),
    (-1, -2), (-1, 2),
    (1, -2), (1, 2),
    (2, -1), (2, 1),
]


def solve_case(H, W, board):
    sr = sc = gr = gc = -1
    for r in range(H):
        row = board[r]
        for c in range(W):
            ch = row[c]
            if ch == 'S':
                sr, sc = r, c
            elif ch == 'G':
                gr, gc = r, c

    if sr == -1 or gr == -1:
        return -1

    visited = [[False] * W for _ in range(H)]
    visited[sr][sc] = True
    q = deque([(sr, sc, 0)])

    while q:
        r, c, d = q.popleft()
        if r == gr and c == gc:
            return d
        for dr, dc in KNIGHT_MOVES:
            nr, nc = r + dr, c + dc
            if 0 <= nr < H and 0 <= nc < W and not visited[nr][nc] and board[nr][nc] != '#':
                visited[nr][nc] = True
                q.append((nr, nc, d + 1))

    return -1


def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    T = int(next(it))
    out = []
    for _ in range(T):
        H = int(next(it))
        W = int(next(it))
        board = [next(it).decode() for _ in range(H)]
        out.append(str(solve_case(H, W, board)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
