class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checknum = set()
        for i in nums:
            if i in checknum:
                return True
            else:
                checknum.add(i)
        return False