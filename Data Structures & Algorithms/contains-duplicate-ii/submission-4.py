class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        #we need to find a subarray len <= k that contains duplicates 
        #we use a hashtable to check for duplicates 
        if len(nums) == 1:
            return False
        freq = set()
        #set up the initial window
        for i in range(min(len(nums), k + 1)):
            if nums[i] in freq:
                return True
            else:
                freq.add(nums[i])
        for j in range(len(nums) - k - 1):
            freq.remove(nums[j])
            if nums[j + k + 1] in freq:
                return True 
            else:
                freq.add(nums[j + k + 1])
        return False
