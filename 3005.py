from typing import List

class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        cnt = [0] * 101
        for num in nums:
            cnt[num] += 1
        
        m = max(cnt)
        return cnt.count(m) * m

Sol = Solution()
print(Sol.maxFrequencyElements([1,2,2,3,1,4])) 