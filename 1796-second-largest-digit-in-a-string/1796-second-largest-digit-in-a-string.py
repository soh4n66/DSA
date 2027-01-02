class Solution:
    def secondHighest(self, s: str) -> int:
        digits = []
        for i in s:
            if i.isdigit():
                digits.append(int(i))

        if len(digits) == 0:
            return -1
        
        uniqueDigit = set(digits)
        sortedUD = sorted(uniqueDigit)

        if len(sortedUD) == 1:
            return -1
        else:
            return sortedUD[-2]