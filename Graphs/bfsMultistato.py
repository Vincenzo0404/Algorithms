from collections import deque
from typing import List

""" https://leetcode.com/problems/shortest-path-to-get-all-keys/description/?envType=study-plan-v2&envId=graph-theory """


class Solution:
    def shortestPathAllKeys(self, grid: List[str]) -> int:
        m = len(grid)
        n = len(grid[0])

        j = 0
        i = 0
        keyMap = {key: 1 << pos for pos, key in enumerate("abcde")}
        totalKeys = 0
        for k, row in enumerate(grid):
            try:
                for char in "abcdef":
                    if row.count(char):
                        totalKeys |= keyMap[char]
                j = row.index("@")
                i = k
            except:
                continue

        q = deque([[i, j, 0]])
        directions = ((0, 1), (1, 0), (-1, 0), (0, -1))

        dist = [[[-1 for _ in range(64)] for _ in range(n)] for _ in range(m)]
        dist[i][j][0] = 0

        while q:
            i, j, keys = q.popleft()
            for di, dj in directions:
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] != "#":
                    cell = grid[ni][nj]
                    if (
                        cell in "ABCDEF" and not keys & keyMap[cell.lower()]
                    ):  # if i don't have the key for the lock skip this path
                        continue

                    foundedKey = keyMap[cell] if cell in "abcdef" else 0
                    newKeys = keys | foundedKey
                    if newKeys == totalKeys:
                        return dist[i][j][keys] + 1
                    if (
                        dist[ni][nj][newKeys] == -1
                    ):  # update dist only if exploring the status for the 1st time
                        dist[ni][nj][newKeys] = dist[i][j][keys] + 1
                        q.append([ni, nj, newKeys])

        return -1


s = Solution()
s.shortestPathAllKeys(["@.a..", "###.#", "b.A.B"])
