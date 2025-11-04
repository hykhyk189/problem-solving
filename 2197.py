from typing import List
import math

class Solution:
    def replaceNonCoprimes(self, nums: List[int]) -> List[int]:
        if len(nums) < 2:
            return nums
      
        index = 0
        x,  y = nums[index], nums[index + 1]

        while index < len(nums) - 1:
            x = nums[index]
            y = nums[index + 1]
            gcd = math.gcd(x, y)
            if gcd > 1:
                lcm = (x * y) // gcd
                nums[index] = lcm
                nums.pop(index + 1)
                index = max(0, index - 1)
                
            else:
                index += 1
        
        return nums
