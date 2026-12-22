class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        memo = {}
        # Returns number of different ways to build nums[i:] such that the total sum equals rem
        def dfs(i: int, rem: int) -> int:
            if i >= n and rem == 0:
                return 1
            if i >= n and rem != 0:
                return 0
            if (i, rem) in memo:
                return memo[(i, rem)]
            
            result = dfs(i+1, rem + nums[i]) + dfs(i+1, rem - nums[i])
            memo[(i, rem)] = result
            return result
                
        
        return dfs(0, target)
