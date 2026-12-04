class Solution(object):
    def happyNumber(self, n):
        slow = n
        fast = n
        while True:
            slow = self.nextNum(slow)  #one step
            fast = self.nextNum(self.nextNum(fast))  #two steps
            if fast == 1:
                return True
            if slow == fast:
                return False
    def nextNum(self, n):
        total = 0
        while n > 0:
            digit = n % 10
            total += digit * digit  #square each digit
            n = n // 10
        return total
print(Solution().happyNumber(19))
