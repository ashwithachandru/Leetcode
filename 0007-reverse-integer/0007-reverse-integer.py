class Solution:
    def reverse(self, x: int) -> int:
        rev = 0
        sign = 1
        if x < 0:
            sign = -1
            x = -x
        if sign == -1:
            limit = 2**31
        else:
            limit = 2**31 - 1
        while x > 0:
            last_digit = x % 10
            if rev > (limit - last_digit) // 10:
                return 0
            rev = rev * 10 + last_digit
            x = x//10
        return rev*sign