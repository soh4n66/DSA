class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans = []
        for i in set(bulbs):
            if bulbs.count(i)%2 != 0:
                ans.append(i)
        
        return sorted(ans)