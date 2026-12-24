class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        targeted = {}
        for key, value in enumerate(nums):
            remaining = target - value
            if remaining in targeted:
                targeted[remaining]
                return [targeted[remaining], key]
            
            targeted[value] = key