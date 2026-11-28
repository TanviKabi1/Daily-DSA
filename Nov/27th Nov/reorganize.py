class Solution(object):
    def reorganize(self, s):
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1  #count chars
        n = len(s)
        if max(freq.values()) > (n + 1) // 2:  #check feasibility
            return ""
        arr = list(freq.keys())
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                if freq[arr[j]] > freq[arr[i]]:  #sort by frequency
                    arr[i], arr[j] = arr[j], arr[i]
        res = [""] * n
        idx = 0
        for ch in arr:
            for _ in range(freq[ch]):
                res[idx] = ch  #fill even positions first
                idx += 2
                if idx >= n:
                    idx = 1  #then fill odd positions
        return "".join(res)

print(Solution().reorganize("aab"))
