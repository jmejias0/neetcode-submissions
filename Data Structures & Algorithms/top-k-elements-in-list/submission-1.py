class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        new_frequency = []
        for n in nums:
            if n in frequency:
                frequency[n] += 1
            else:
                frequency[n] = 1
        sorted_nums = sorted(frequency.items(), key = lambda nums:nums[1], reverse = True)
        for maximos in sorted_nums[0:k]:
            new_frequency.append(maximos[0])
        return new_frequency
     
     