from typing import List

class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        nums.sort()

        for longest in range(len(nums) - 1, 1, -1):
            left, right = 0, longest - 1

            while left < right:
                if nums[left] + nums[right] > nums[longest]:
                    self.count += right - left
                    right -= 1
                else:
                    left += 1