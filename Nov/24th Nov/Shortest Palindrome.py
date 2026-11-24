class Solution(object):
    def shortPal(self, s):
        end = len(s)

        while end > 0:
            left, right = 0, end - 1
            valid = True

            while left < right:
                if s[left] != s[right]:
                    valid = False  #not a palindrome
                    break
                left += 1
                right -= 1

            if valid:
                break  #longest palindromic prefix found
            end -= 1

        extra = ""
        for i in range(len(s) - 1, end - 1, -1):
            extra += s[i]  #reverse remaining suffix

        return extra + s

print(Solution().shortPal("aacecaaa"))
