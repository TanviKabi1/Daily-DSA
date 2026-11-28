class Solution(object):
    def rearrange(self, s, target):
        freq = {}
        need = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1  #count source
        for ch in target:
            need[ch] = need.get(ch, 0) + 1  #count target
        ans = float("inf")
        for ch in need:
            if ch not in freq:
                return 0
            ans = min(ans, freq[ch] // need[ch])  #possible copies
        return ans

print(Solution().rearrange("ilovecodingonleetcode", "code"))
