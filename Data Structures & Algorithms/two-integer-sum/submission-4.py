class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #we hash the table so that we can look up the complement in o(1) time 
        hashed = {}
        for i in range(len(nums)):
            hashed[nums[i]] = i
        for i in range(len(nums)):
            complement = target - nums[i]
            if (hashed.get(complement) != None and hashed.get(complement) != i):
                return[i, hashed.get(complement)]
