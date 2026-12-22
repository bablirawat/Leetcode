class Solution(object):
    def minDeletion(self, s, k):
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        counts = sorted(freq.values())

        if len(counts) <= k:
            return 0

        return sum(counts[:len(counts) - k])