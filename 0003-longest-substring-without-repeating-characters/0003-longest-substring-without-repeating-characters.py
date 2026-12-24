class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLen=0
        seen=set()
        for i in range(len(s)):
            length=0
            for j in range(i,len(s)):
                if s[j] in seen:
                    break
                seen.add(s[j])
                length+=1
            maxLen=max(maxLen,length)
            seen.clear()
        return maxLen

