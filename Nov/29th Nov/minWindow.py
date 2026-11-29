class Solution(object):
    def minWindow(self, s, t):
        need = {}
        for ch in t:
            need[ch] = need.get(ch, 0) + 1  #count target
        window = {}
        left = 0
        matched = 0
        minLen = float("inf")
        ans = ""
        for right in range(len(s)):
            ch = s[right]
            window[ch] = window.get(ch, 0) + 1  #expand window
            if ch in need and window[ch] == need[ch]:
                matched += 1
            while matched == len(need):
                if right - left + 1 < minLen:
                    minLen = right - left + 1
                    ans = s[left:right + 1]
                x = s[left]
                window[x] -= 1  #shrink window
                if x in need and window[x] < need[x]:
                    matched -= 1
                left += 1
        return ans

print(Solution().minWindow("ADOBECODEBANC", "ABC"))
