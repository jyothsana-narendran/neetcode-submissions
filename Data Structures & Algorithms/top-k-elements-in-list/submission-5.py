class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #make a frequency hashtable 
        #the frequencies can only take certain values (use that to your advantage)
        freqs = {}
        for i in range(len(nums)):
            freqs[nums[i]] = freqs.setdefault(nums[i], 0) + 1
        sorted = [[] for i in range(len(nums) + 1)]
        for key,value in freqs.items():
            sorted[value].append(key)
        sol = []
        for i in range(len(sorted) - 1, -1, -1):
            if (k == 0):
                return sol
            else:
                if sorted[i] != 0:
                    sol += sorted[i]
                    k -= len(sorted[i])
        
        
        
        
        
        #we need to store the frequencies in a hashtable 
        #we sort the frequencies using bucket sort 
        '''freq = {}
        sorted_freq = [[] for i in range(len(nums) + 1)]
        sol = []
        for i in range(len(nums)):
            freq[nums[i]] = freq.setdefault(nums[i], 0) + 1
        for key, value in freq.items():
            sorted_freq[value].append(key)
        for i in range(len(nums), -1, -1):
            if k == 0:
                return sol
            sol = sol + sorted_freq[i]
            k = k - len(sorted_freq[i])'''

