class Solution:
    def build_end_lengths(self, nums: list[int]) -> list[int]:
        n = len(nums)
        end_here = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                end_here[i] = end_here[i - 1] + 1
        return end_here

    def build_start_lengths(self, nums: list[int]) -> list[int]:
        n = len(nums)
        start_here = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                start_here[i] = start_here[i + 1] + 1
        return start_here

    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        end_here = self.build_end_lengths(nums)
        start_here = self.build_start_lengths(nums)
        ans = max(end_here)

        for i in range(n):
            if i > 0:
                ans = max(ans, end_here[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, start_here[i + 1] + 1)
            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, end_here[i - 1] + 1 + start_here[i + 1])
        return ans