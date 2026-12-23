class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freq = {}
        sol = []
        for i in range(len(nums)):
            freq[nums[i]] = freq.setdefault(nums[i], 0) + 1
        for key,value in freq.items():
            if value > len(nums) / 3:
                sol.append(key)
        return sol

