class Solution:
    def doesAliceWin(self, s: str) -> bool:
        num_vowels = sum(1 for char in s if char in 'aeiou')

        return num_vowels > 0