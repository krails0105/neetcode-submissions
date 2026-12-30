class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        vectors = [(-1,0), (1,0), (0,-1), (0,1)]
        q = deque()
        for r_idx, row in enumerate(grid):
            for c_idx, col in enumerate(row):
                if col == 2:
                    q.append((r_idx, c_idx, 0))

        ret = 0
        
        while q:
            r,c,_count = q.popleft()
            # is_rotten = False
            print(r,c)
            for v in vectors:
                target_r = r + v[0]
                target_c = c + v[1]
                if 0 <= target_r < len(grid) and 0 <= target_c < len(grid[0]):
                    if grid[target_r][target_c] == 1:
                        print(target_r, target_c, ret)
                        # is_rotten = True
                        grid[target_r][target_c] = 2
                        new_count = _count+1
                        q.append((target_r,target_c, new_count))
            # if is_rotten:
                # ret += 1
            ret = max(ret, _count)

        for r_idx, row in enumerate(grid):
            for c_idx, col in enumerate(row):
                if col == 1:
                    return -1
        return ret

