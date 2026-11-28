class Solution:
    # 1. Defining dfs(...) with certainty
    #   Fill in this exact template every time:
    #       dfs(params) = same question/return type as the main problem, using what each parameter restricts.
    # 
    # 2. Ordering base cases (always in this order)
    #   Ask two questions, Win first, Invalid second:
    #       1. Goal / Win state first: "Did I already succeed?"
    #       2. Invalid / Out-of-bounds second: "Did I overshoot or run out of items without winning?"
    def canPartitionTD(self, nums: List[int]) -> bool:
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

            memo[(i, rem)] = dfs(i-1, rem-nums[i]) or dfs(i-1, rem)

            return memo[(i, rem)]
        
        return dfs(len(nums)-1, half)

    # BU
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        n, half = len(nums), total // 2
        dp = [[False] * (half + 1) for _ in range(n+1)]
        for i in range(n+1):
            dp[i][0] = True # sum 0 is always reachable (pick nothing)
        
        for i in range(1, n+1):
            num = nums[i-1]
            for rem in range(1, half+1):
                skip = dp[i-1][rem]
                take = dp[i-1][rem-num] if num <= rem else False
                dp[i][rem] = skip or take
        return dp[n][half]














    