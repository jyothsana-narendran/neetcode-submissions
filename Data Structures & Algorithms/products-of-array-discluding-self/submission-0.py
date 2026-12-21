class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        products = [1] * len(nums)
        prefix = 1
        suffix = 1
        #find the prefix product
        for i in range(1, len(nums)):
            prefix = prefix * nums[i - 1]
            products[i] = prefix
        #find the suffix product
        for j in range(len(nums) - 2, -1, -1):
            suffix = suffix * nums[j + 1]
            products[j] *= suffix
        return products