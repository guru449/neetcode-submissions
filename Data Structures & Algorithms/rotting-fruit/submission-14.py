class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        m = len(grid)
        n = len(grid[0])

        fresh = 0
        rottens = deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh += 1
                if grid[i][j] == 2:
                    rottens.append((i,j))
        time = 0

        def helper(i,j):
            nonlocal fresh
            dir = [[0,1], [1,0], [-1,0], [0,-1]]
            for d in dir:
                row = i + d[0]
                col  = j+d[1]
                if row < 0 or col < 0 or row >= m or col >= n:
                    continue
                else:
                    if grid[row][col] == 1:
                        grid[row][col] = 2
                        rottens.append((row, col))
                        fresh -= 1

        print(fresh)

        while fresh > 0 and len(rottens) > 0:
            for i in range(len(rottens)):
                row, col = rottens.popleft()
                helper(row, col)
            time += 1


        if fresh == 0:
            return time
        else:
            return -1

