class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        sorted_freq = [[] for i in range(len(nums) + 1)]
        freq = {}
        ans = []
        for i in range(len(nums)):
            freq[nums[i]] = freq.setdefault(nums[i], 0) + 1
        for key, value in freq.items():
            sorted_freq[value].append(key)
        for i in range(len(sorted_freq) - 1, 0, -1):
            if len(sorted_freq[i]) != 0:
                ans.extend(sorted_freq[i])
                k -= len(sorted_freq[i])
            if k == 0:
                return ans
