class Solution(object):
    def countPal(self, s):
        ans = 0

        for i in range(len(s)):
            left = right = i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                ans += 1  #count palindrome
                left -= 1
                right += 1

            left, right = i, i + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                ans += 1  #count palindrome
                left -= 1
                right += 1

        return ans

print(Solution().countPal("aaa"))
