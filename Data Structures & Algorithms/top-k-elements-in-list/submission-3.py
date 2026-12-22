class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #we need to store the frequencies in a hashtable 
        #we sort the frequencies using bucket sort 
        freq = {}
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
            k = k - len(sorted_freq[i])

