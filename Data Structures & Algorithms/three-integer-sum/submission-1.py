class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #find the complement 
        #for each complement, you use two pointers to find the indices resulting in the complment 
        sol = set()
        #check if we need to implement our own sort later 
        nums.sort()
        for i in range(len(nums)):
            complement = 0 - nums[i]
            l, r = i + 1, len(nums) - 1
            while (l < r):
                if (nums[l] + nums[r] == complement):
                    sol.add((nums[i], nums[l], nums[r]))
                    l += 1
                elif (nums[l] + nums[r] > complement):
                    r -= 1
                else:
                    l += 1
        return list(list(i) for i in sol)
