class Solution:
    def maxFreqSum(self, s: str) -> int:
        vowels = [0] * 26
        consonant = [0] * 26
        for char in s:
            if char in 'aeiou':
              vowels[ord(char) - ord('a')] += 1
            else:
              consonant[ord(char) - ord('a')] += 1
        
        return max(vowels) + max(consonant)