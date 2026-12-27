class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a=sorted(nums)
        if len(a)==len(set(a)):
            return False
        return True