class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []

        for i, val in enumerate(temperatures):
            while stack and stack[-1][1] < val:
                kIndex, kValue = stack.pop()
                res[kIndex] = i - kIndex
            else:
                stack.append((i, val))
        return res
        
        # stack = 22 
        