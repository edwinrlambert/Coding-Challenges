class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # Create dictionaries to store character count of each letter for string s and string t.
        countS = {}
        countT = {}

        # Loop through `s` and update countS.
        for char in s:
            countS[char] = countS.get(char, 0) + 1

        # Loop through `t` and update countT.
        for char in t:
            countT[char] = countT.get(char, 0) + 1

        # Check if both dictionaries qual
        return countS == countT
