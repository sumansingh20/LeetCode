class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cnt = {}
        for ch in s:
            cnt[ch] = cnt.get(ch, 0) + 1
        freq = sorted(cnt.values())
        if len(freq) <= k:
            return 0
        return sum(freq[:len(freq) - k])