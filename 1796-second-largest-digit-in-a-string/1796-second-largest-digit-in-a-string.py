class Solution:
    def secondHighest(self, s: str) -> int:
        highest = -1
        secondHighest = -1
        for i in s:
            if i.isdigit():
                digit = int(i)

                if digit>highest:
                    secondHighest = highest
                    highest = digit
                elif digit<highest and digit>secondHighest:
                    secondHighest = digit

        return secondHighest