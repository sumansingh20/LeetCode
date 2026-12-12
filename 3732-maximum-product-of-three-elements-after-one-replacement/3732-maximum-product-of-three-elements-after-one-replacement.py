class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        bound = 100000
        mx1 = mx2 = float('-inf')
        mn1 = mn2 = float('inf')

        for num in nums:
            if num >= mx1:
                mx2 = mx1
                mx1 = num
            elif num > mx2:
                mx2 = num

            if num <= mn1:
                mn2 = mn1
                mn1 = num
            elif num < mn2:
                mn2 = num

        best_pair_prod = max(mx1 * mx2, mn1 * mn2, -mn1 * mx1)
        return best_pair_prod * bound