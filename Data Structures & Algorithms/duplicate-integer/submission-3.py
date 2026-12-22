class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        repeated_nums = {}
        for n in nums:
            if n in repeated_nums.keys():
                return True
            else:
                repeated_nums[n] = 1
                
        return False