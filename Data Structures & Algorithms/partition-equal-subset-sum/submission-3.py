class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # each number can be used at most once
        # boolean (feasibility) DP
        if sum(nums) % 2 != 0:
            return False
        half = sum(nums) // 2
        memo = {}

        # dfs(i, rem) = from nums[0...i+1], there exists a subset such that sum(subset) = rem
        def dfs(i, rem) -> bool:
            if rem == 0: # BASE CASE - SUCCESS:
                return True # because we can always pick zero elements to form sum(subset) = 0
            if i < 0 or rem < 0: # BASE CASE - FAILURE:
                return False # either ran out of elements before reaching rem = 0, or overshot past rem

            if (i, rem) in memo:
                return memo[(i, rem)]

            take_curr = dfs(i-1, rem-nums[i])
            skip_curr = dfs(i-1, rem)
            
            memo[(i, rem)] = take_curr or skip_curr

            return memo[(i, rem)]
        
        return dfs(len(nums)-1, half)