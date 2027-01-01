class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #we hash the table so that we can look up the complement in o(1) time 
        hashed = {}
        for i in range(len(nums)):
            hashed[nums[i]] = i
        for i in range(len(nums)):
            comp = target - nums[i]
            if (comp in hashed):
                if hashed[comp] != i:
                    return [i, hashed[comp]]
        return [0]