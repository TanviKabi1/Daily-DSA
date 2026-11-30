class Solution(object):
    def compareVer(self, version1, version2):
        a = version1.split(".")
        b = version2.split(".")
        n = max(len(a), len(b))
        for i in range(n):
            x = int(a[i]) if i < len(a) else 0  #missing revision is zero
            y = int(b[i]) if i < len(b) else 0
            if x > y:
                return 1
            if x < y:
                return -1
        return 0

print(Solution().compareVer("1.2", "1.10"))
