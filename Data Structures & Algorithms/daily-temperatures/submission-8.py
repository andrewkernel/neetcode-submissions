class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)

        for i, val in enumerate(temperatures):
            while stack and stack[-1][1] < val:
                sIndex, sVal, = stack.pop()
                res[sIndex] = i - sIndex
                print(sIndex)
            else:
                stack.append((i, val))
        return res