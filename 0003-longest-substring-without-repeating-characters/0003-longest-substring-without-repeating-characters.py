class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Brute Force approach
        # maxLen=0
        # seen=set()
        # for i in range(len(s)):
        #     length=0
        #     for j in range(i,len(s)):
        #         if s[j] in seen:
        #             break
        #         seen.add(s[j])
        #         length+=1
        #     maxLen=max(maxLen,length)
        #     seen.clear()
        # return maxLen

        seen = set()
        left = 0
        maxLen = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])  
            maxLen = max(maxLen, right - left + 1)

        return maxLen

