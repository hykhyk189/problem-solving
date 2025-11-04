class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        words = text.split()
        broken_set = set(brokenLetters)

        for letter in broken_set:
            words = [word for word in words if letter not in word]
          
        return len(words)