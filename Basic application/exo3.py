class ValidParenthese:
    def is_valid(self, s: str) -> bool:
        stack = []
        mapping = {')': '(', '}': '{', ']': '['}
        for char in s:
            if char in mapping.values():
                stack.append(char)
            elif char in mapping:
                if not stack or stack.pop() != mapping[char]:
                    return False
        return not stack

print(ValidParenthese().is_valid("()[]{}")) 
print(ValidParenthese().is_valid("([)]"))    
