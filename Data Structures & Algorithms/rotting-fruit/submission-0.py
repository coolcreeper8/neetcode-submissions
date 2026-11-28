from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rottTime = {}
        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == 1:
                    rottTime[(x,y)] = 10000
                if grid[x][y] == 2:
                    rottTime[(x,y)] = 0

        def neighbors(coord):
            x = coord[0]
            y = coord[1]
            output = []
            if x != 0:
                output.append((x-1,y))
            if x != len(grid) - 1:
                output.append((x+1,y))
            if y != 0:
                output.append((x,y-1))
            if y != len(grid[0]) - 1:
                output.append((x,y+1))
            return output
        

        def bfs(start):
            seen = set()
            queue = deque([start])
            seen.add(start)
            while queue:
                coord = queue.popleft()
                for n in neighbors(coord):
                    x = n[0]
                    y = n[1]
                    if (x,y) not in seen:
                        if grid[x][y] == 1:
                            seen.add((x,y))
                            queue.append((x,y))
                            rottTime[(x,y)] = min(rottTime[(x,y)],rottTime[coord[0],coord[1]] + 1)
        
        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == 2:
                    bfs((x,y))
        max1 = 0
        for x in range(len(grid)):
            for y in range(len(grid[0])):
                if grid[x][y] == 1:
                    if rottTime[(x,y)] == 10000:
                        return -1
                    max1 = max(max1, rottTime[(x,y)])

        return max1

        
        