class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        res = 0

        for num in seen:
            if (num-1) not in seen:
                cur = 1
                nxt = num+1
                while nxt in seen:
                    cur +=1 
                    nxt += 1
                res = max(res, cur)
        return res


        