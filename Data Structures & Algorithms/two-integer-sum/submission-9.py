class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # nums = [3,4,5,6] target = 7

        seen = {}

        # key: index value: value

        for i, num in enumerate(nums):
            # 0: 3
            complement = target - num 
            if complement in seen:
                return [seen[complement], i]
            seen[num] = i
        
        