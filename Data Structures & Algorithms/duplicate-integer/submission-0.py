class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen_elems = set()
        for i in nums:
            if i in seen_elems:
                return True
            else:
                seen_elems.add(i)
        return False
