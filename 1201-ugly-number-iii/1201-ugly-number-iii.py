
class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        left = 1
        right = 2 * 10**9

        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        def lastcommon(x, y):
            return (x * y) // gcd(x, y)

        def count(num):
            return (num // a + num // b + num // c
                    - num // lastcommon(a, b)
                    - num // lastcommon(b, c)
                    - num // lastcommon(c, a)
                    + num // lastcommon(lastcommon(a, b), c))

        while left < right:
            mid = (left + right) // 2

            if count(mid) >= n:
                right = mid
            else:
                left = mid + 1

        return left
