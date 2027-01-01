class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        startWindowIndex = 0
        freq_map = {}
        maxFreq = 0
        result = 0

        for endWindowIndex in range(len(s)):
            freq_map[s[endWindowIndex]] = freq_map.get(s[endWindowIndex], 0) + 1
            maxFreq = max(freq_map[s[endWindowIndex]], maxFreq)

            while (endWindowIndex-startWindowIndex+1) - maxFreq > k:
                freq_map[s[startWindowIndex]] -= 1
                startWindowIndex += 1
            
            result = max(endWindowIndex-startWindowIndex+1, result)
        return result


        