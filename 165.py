
class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        numbers1 = list(map(int, version1.split('.')))
        numbers2 = list(map(int, version2.split('.')))
        
        max_length = max(len(numbers1), len(numbers2))
        numbers1.extend([0] * (max_length - len(numbers1)))
        numbers2.extend([0] * (max_length - len(numbers2)))

        for n1, n2 in zip(numbers1, numbers2):
            if n1 < n2:
                return -1
            elif n1 > n2:
                return 1
        
        return 0
        

Sol = Solution()
print(Sol.compareVersion("1.2", "1.10")) 