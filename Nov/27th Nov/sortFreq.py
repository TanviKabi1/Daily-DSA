class Solution(object):
    def sortFreq(self, s):
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1  #count chars
        arr = list(freq.keys())
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                if freq[arr[j]] > freq[arr[i]]:  #sort by frequency
                    arr[i], arr[j] = arr[j], arr[i]
        ans = ""
        for ch in arr:
            ans += ch * freq[ch]  #append repeated chars
        return ans

print(Solution().sortFreq("tree"))
