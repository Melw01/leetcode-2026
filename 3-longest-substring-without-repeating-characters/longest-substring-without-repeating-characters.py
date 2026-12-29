class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # 2-pointer and a set to track repeated char

        left = 0
        max_len = 0
        char_set = set()

        for right in range(len(s)):
            # i set has character, remove the character, then move left pointer up one. do we need a while loop 
            # add current character at the right pointer
            # see current max length 

            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            char_set.add(s[right])
            max_len = max(max_len, right - left +1)
        return max_len