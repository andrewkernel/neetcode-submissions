class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        freq = {}
        freq2 = {}

        for i in range(len(s1)):
            freq[s1[i]] = freq.get(s1[i], 0) + 1
            freq2[s2[i]] = freq2.get(s2[i], 0) + 1
        
        if freq == freq2:
            return True
        k = len(s1)
        for i in range(len(s1), len(s2)):
            freq2[s2[i]] = freq2.get(s2[i], 0) + 1
            freq2[s2[i-k]] -= 1

            if freq2[s2[i-k]] == 0:
                del freq2[s2[i-k]]
            
            if freq == freq2:
                return True
        
        return False




