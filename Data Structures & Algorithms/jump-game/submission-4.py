class Solution:
    def canJump(self, nums: List[int]) -> bool:

        hm = {}

        def dfs(i):
            if i in hm:
                return hm[i]
            if i >= len(nums) - 1:
                return True
            hm[i] = False
            for j in range(i + 1, i + 1 + nums[i]):
                if dfs(j):
                    hm[i] = True
                    break
            return hm[i]
        
        return dfs(0)
        