class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Creating a set to store the numbers we've seen.
        seen = set()

        """Iterate over the nums and return 
        if the list contains a duplicate entry or not."""
        for n in nums:
            if n in seen:
                return True
            seen.add(n)
        return False
