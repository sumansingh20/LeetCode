class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        def lcm(x, y):
            return (x * y) // gcd(x, y)
        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)
        low = 1
        high = 2 * 10**9
        while low < high:
            mid = (low + high) // 2
            cnt = (
                mid // a
                + mid // b
                + mid // c
                - mid // ab
                - mid // ac
                - mid // bc
                + mid // abc
            )
            if cnt < n:
                low = mid + 1
            else:
                high = mid
        return low