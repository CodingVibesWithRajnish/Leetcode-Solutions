class Solution:
    def alternateDigitSum(self, n: int) -> int:
        s = str(n)
        total = 0

        for i in range(len(s)):
            digit = int(s[i])

            if i % 2 == 0:
                total += digit
            else:
                total -= digit

        return total