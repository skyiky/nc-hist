class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        memo = {}

        # Returns number of different ways to build nums[i:] such that the total sum equals rem
        def dfs(i: int, rem: int) -> int:
            if i >= n:
                return 1 if rem == 0 else 0

            if (i, rem) in memo:
                return memo[(i, rem)]
            
            positive = dfs(i+1, rem + nums[i])
            negative = dfs(i+1, rem - nums[i])

            memo[(i, rem)] = positive + negative
            return memo[(i, rem)]
                
        
        return dfs(0, target)
