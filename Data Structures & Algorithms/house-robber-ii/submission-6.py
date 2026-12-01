class Solution:
    def rob_linear(self, nums: List[int], start: int, end: int) -> int:
            prev2 = 0
            prev1 = 0

            for i in range(start, end):
                curr = max(nums[i] + prev2, prev1)
                prev2, prev1 = prev1, curr
            
            return prev1

    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        return max(self.rob_linear(nums, 0, n-1), self.rob_linear(nums, 1, n))
    