class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        exp = {
    '(': ')',
    '[': ']',
    '{': '}'}
        for char in s:
            if char in exp:
                stack.append(char)
            elif char in exp.values():
                if not stack or exp[stack.pop()]!=char:
                    return False 
        return len(stack)== 0
                 
        
