class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        #use the triplet algo from the previous attempt 
        #find elem number 4 using the complement strat 
        sol = set()
        nums.sort()
        for i in range(len(nums)):
            #find the complement first
            comp = target - nums[i]
            for j in range(i + 1, len(nums)):
                inner_comp = comp - nums[j]
                l, r = j + 1, len(nums) - 1
                while (l < r):
                    if nums[l] + nums[r] > inner_comp:
                        r -= 1
                    elif nums[l] + nums[r] == inner_comp:
                        sol.add((nums[i], nums[j], nums[l], nums[r]))
                        l += 1
                    else:
                        l += 1
        ans = [list(i) for i in list(sol)]
        return ans
                        
