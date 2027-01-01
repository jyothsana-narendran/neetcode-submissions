class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        left = 0
        right = 0
        longest = 0
        dupes = 0
        if (len(nums) == 0):
            return 0

        while right < len(nums) - 1:
            if nums[right + 1] - nums[right] == 1:
                right += 1
            elif nums[right] == nums[right + 1]:
                right += 1
                dupes += 1
            else:
                if longest < right - left + 1 - dupes:
                    longest = right - left + 1 - dupes
                right += 1
                left = right
                dupes = 0
        if longest < right - left + 1 - dupes:
            longest = right - left + 1 - dupes
        return longest
        
        
        
        
        
        
        #the sort runs in O(n) time
        '''nums.sort()
        #remove duplicates from sorted in O(n) time 
        #[0,1,1,2,3,4,5,6]
        #[2,3,4,5,10,20]
        left = 0 
        right = 0
        if (len(nums) == 0):
            return 0
        final_consec = 0
        curr_consec = 1
        #if right is one greater than left or the same as left then shift the right pointer 
        #if right is same as left then do not increase the longest consec 
        #if the right violates, then shift the left til its one less or equal to the right
        while right < len(nums) - 1:
            if nums[right] + 1 == nums[right + 1]:
                right += 1
                curr_consec += 1
            elif nums[right] == nums[right + 1]:
                right += 1
            else:
                #document the length of longest consec 
                if final_consec < curr_consec:
                    final_consec = curr_consec
                curr_consec = 1
                right += 1
                left = right
                
        if final_consec < curr_consec:
            final_consec = curr_consec
        return final_consec'''
                

                
            
