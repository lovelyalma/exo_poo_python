class ReverseString:
    def reverse_words(self, s: str) -> str:
        return " ".join(s.split()[::-1])

print(ReverseString().reverse_words("hello .py")) 
