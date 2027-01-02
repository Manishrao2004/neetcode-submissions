class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        vis=set()
        res=0

        rows,cols = len(grid), len(grid[0])

        def bfs(r,c):
            q= collections.deque()
            q.append((r,c))
            vis.add((r,c))

            dir=[(0,-1),(0,1), (-1,0),(1,0)]

            while q:
                row,col= q.popleft()
                
                for dr, dc in dir:
                    r=row+dr
                    c=col+dc
                    if (r in range(rows) and c in range(cols) and grid[r][c]=="1" and (r,c) not in vis):
                        q.append((r,c))
                        vis.add((r,c))


        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in vis:
                    bfs(r,c)
                    res+=1
        
        return res

        