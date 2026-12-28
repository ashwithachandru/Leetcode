class Solution:
    def reverse(self, x: int) -> int:
        rev = 0
        sign = 1
        if x < 0:
            sign = -1
            x = -x

        while x > 0:
            last_digit = x % 10
            
            if rev > (2**31 - last_digit) // 10:
                return 0    
            rev = rev * 10 + last_digit
            x //= 10
        rev = rev*sign
        if rev < -2**31 or rev > 2**31-1:
            return 0
        return rev