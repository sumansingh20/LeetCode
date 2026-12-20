class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            mx = nums[i]
            mn = nums[i]
            for j in range(i + 1, n):
                if nums[j] > mx:
                    mx = nums[j]
                if nums[j] < mn:
                    mn = nums[j]
                ans += mx - mn
        return ans
