class Solution(object):
    def reverseString(self, s):
        left = 0
        right = len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]  #swap chars
            left += 1
            right -= 1
        return s

print(Solution().reverseString(["h", "e", "l", "l", "o"]))
