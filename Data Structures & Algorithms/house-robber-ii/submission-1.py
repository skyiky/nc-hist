class Solution:
    def rob_linear(self, nums: List[int]) -> int:
            n = len(nums)
            memo = {}

            def dfs(i: int) -> int:
                if i >= n:
                    return 0
                if i in memo:
                    return memo[i]
                memo[i] = max(nums[i] + dfs(i+2), dfs(i+1))
                return memo[i]

            return dfs(0)

    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        return max(self.rob_linear(nums[:-1]), self.rob_linear(nums[1:]))
    