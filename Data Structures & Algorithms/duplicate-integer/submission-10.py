class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # nums = [1, 2, 3, 3]

        seen = set()

        for num in nums:
            if num not in seen:
                seen.add(num)
            else:
                return True
        return False 