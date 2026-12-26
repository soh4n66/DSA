class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = {}
        for i in bulbs:
            if i in freq:
                freq[i]+=1
            else:
                freq[i] = 1

        ans=[]
        for i in freq:
            if freq[i]%2 != 0:
                ans.append(i)
        
        return sorted(ans)