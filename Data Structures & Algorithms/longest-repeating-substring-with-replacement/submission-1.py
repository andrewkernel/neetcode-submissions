class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        length = 0
        freq = {}
        maxFreq = 0

        for r in range(len(s)):
            freq[s[r]] = freq.get(s[r], 0) + 1
            maxFreq = max(freq[s[r]], maxFreq)

            while (r-l+1) - maxFreq > k:
                freq[s[l]] -= 1
                l += 1
            
            length = max(r-l+1, length)
        return length
            
        
        