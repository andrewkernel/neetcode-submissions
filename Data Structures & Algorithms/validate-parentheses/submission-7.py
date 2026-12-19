class Solution:
    def isValid(self, s: str) -> bool:
        check = {")": "(", "}":"{", "]":"["}
        stack = []

        for char in s:
            if char not in check:
                stack.append(char)
            elif stack and check[char] == stack[-1]:
                stack.pop()
            else:
                return False
        return not stack
        