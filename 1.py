from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sorted_nums = sorted(nums)
        l, r = 0, len(nums) - 1

        while l < r:
            curr = sorted_nums[l] + sorted_nums[r]
            if curr == target:
                if sorted_nums[l] == sorted_nums[r]:
                  left = nums.index(sorted_nums[l])
                  return [left, nums.index(sorted_nums[r], left + 1)]
                else:
                  return [nums.index(sorted_nums[l]), nums.index(sorted_nums[r])]
            elif curr < target:
                l += 1
            else:
                r -= 1  

Sol = Solution()
print(Sol.twoSum([3, 3], 6))