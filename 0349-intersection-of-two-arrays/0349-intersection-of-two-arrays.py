class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        freq = {}
        for num in nums1:
            freq[num] = 1
        
        result = []

        for num in nums2:
            if num in freq:
                result.append(num)
                del freq[num]

        return result