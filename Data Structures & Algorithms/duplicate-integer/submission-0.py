class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        shash = set()

        for nu in nums:
            if nu in shash:
                return True
            shash.add(nu)
        return False 
            