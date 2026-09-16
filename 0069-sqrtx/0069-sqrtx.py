class Solution:
    def mySqrt(self, x: int) -> int:
        left,right=0,x

        while left<=right:

            mid = left+ (right-left) // 2

            approx = mid * mid

            if approx == x:
                return mid
            elif approx < x :
                left = mid + 1
            else:
                right = mid - 1

        return right
                